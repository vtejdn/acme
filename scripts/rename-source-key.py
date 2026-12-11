#!/usr/bin/env python3
"""Rename a selected citation key. Preview the changes by default."""

from contextlib import nullcontext
import json
import os
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import quote, unquote
from uuid import uuid4

from acme.markdown import CODE_SPAN, protected, visible
from acme.names import SOURCE_KEY, native_j_file
from acme.storage import command, locked, ordinary, read_json, replace, require, write_json


AUDITS = 'mathematics/audits/literature'
CONTENTS = 'mathematics/literature/contents'
PDF = 'mathematics/literature/pdf'
CONFIG = 'repository/config.json'
SKIP = {'.tmp', '__pycache__', 'build', 'figure', 'outputs'}
LINK = r'(\]\([ \t]*|^ {0,3}\[[^]]+\]:[ \t]*)(<[^>\r\n]+>|[^()<>\s]+)(?=\)|\s|$)'
MARKDOWN_TOKEN = re.compile(CODE_SPAN + r'|<!--.*?(?:-->|$)|' + LINK)
BIB_START = re.compile(r'(?im)(?=^[ \t]*@[a-z]+\s*[{(])')
BIB_HEAD = re.compile(r'(?is)([ \t]*@([a-z]+)\s*[{(]\s*)([^,\s{}()]+)(\s*,)')
TEX = re.compile(
    r'(?m)(?<!\\)%[^\n]*|\\begin\{(verbatim\*?|lstlisting|minted)\}[\s\S]*?\\end\{\1\}'
    r'|\\verb\*?(?P<delimiter>[^a-zA-Z0-9\s]).*?(?P=delimiter)'
    r'|(?<!\\)(?P<command>\\(?:[a-zA-Z]*cite[a-zA-Z]*|nocite)\*?(?:\s*\[[^\[\]]*\]){0,2}\s*\{)'
    r'(?P<keys>[^{}]*)(?=\})')


def renamed_path(path, old, new):
    for base in (AUDITS, CONTENTS, PDF):
        prefix = base + '/'
        if not path.startswith(prefix):
            continue
        name, separator, tail = path[len(prefix):].partition('/')
        if name == old:
            return prefix + new + separator + tail
        extension = '.md' if base == CONTENTS else '.pdf'
        if base != AUDITS and name.endswith(extension) and (name == old + extension or name.startswith(old + '--')):
            return prefix + new + name[len(old):] + separator + tail
    return path


def key_mentions(key):
    return re.compile(rf'(?<![A-Za-z0-9+_-]){re.escape(key)}(?=$|[^A-Za-z0-9+_-]|--|-u[0-9])', re.I)


def folder_files(folder):
    if not folder.is_dir():
        return
    for parent, directories, files in folder.walk():
        directories[:] = sorted(name for name in directories if name not in SKIP
                                and not (parent / name).is_junction() and not (parent / name).is_symlink())
        yield from (parent / name for name in sorted(files))


def bib_fields(text):
    start = depth = 0
    quoted = False
    for token in re.finditer(r'\\.|[{}",)]', text):
        symbol = token[0]
        if symbol == '{':
            depth += 1
        elif symbol == '}' and depth:
            depth -= 1
        elif symbol == '"' and not depth:
            quoted = not quoted
        elif not depth and not quoted and symbol in ',})':
            yield text[start:token.start()]
            yield symbol
            start = token.end()
            if symbol != ',':
                break
    yield text[start:]


def bibliography(text, old, new, found_keys):
    bom = '\ufeff' if text.startswith('\ufeff') else ''
    blocks = BIB_START.split(text[len(bom):])
    entries = [BIB_HEAD.match(block) for block in blocks]
    keys = [match[3] for match in entries if match and match[2].lower() not in {'comment', 'preamble', 'string'}]
    found_keys.update(keys)
    require(keys.count(old) <= 1, f'Repeated bibliography key: {old}')
    escaped = re.escape(old)
    references = re.compile(r'(\s*(?i:crossref|xref)\s*=\s*)'
                            rf'(\{{\s*{escaped}\s*\}}|"\s*{escaped}\s*")(\s*)')
    for index, (block, match) in enumerate(zip(blocks, entries)):
        if not match or match[2].lower() in {'comment', 'preamble', 'string'}:
            continue
        key = new if match[3] == old else match[3]
        fields = []
        for field in bib_fields(block[match.end():]):
            reference = references.fullmatch(field)
            fields.append(reference[1] + reference[2].replace(old, new) + reference[3] if reference else field)
        blocks[index] = match[1] + key + match[4] + ''.join(fields)
    return bom + ''.join(blocks)


def citations(text, old, new):
    def update(match):
        if match['keys'] is None:
            return match[0]
        keys = re.sub(rf'(^|,)(\s*){re.escape(old)}(?=\s*(?:,|$))',
                      lambda item: item[1] + item[2] + new, match['keys'])
        return match['command'] + keys
    return TEX.sub(update, text)


def markdown(text, source, old, new, excluded, bare):
    raw_lines = text.splitlines(keepends=True)
    front_matter_end = next((i for i, line in enumerate(raw_lines[1:], 1) if line.strip() == '---'), 0)
    if not raw_lines or raw_lines[0].lstrip('\ufeff').strip() != '---':
        front_matter_end = 0
    old_anchor, new_anchor = old.lower(), new.lower()
    anchor = re.compile(rf'^{re.escape(old_anchor)}(-u[0-9]{{3,}})$')
    key = re.compile(rf'(?<![A-Za-z0-9+_-]){re.escape(old)}(?![A-Za-z0-9+_-])')
    mention = key_mentions(old)
    origin = re.compile(r"""acme-source://[^\s<>)\]"']+""")
    declaration = re.compile(r'''^([ \t]{0,3}<a id=["'])([^"']+)(["']></a>\s*)$''')

    def destination(href, *, root_relative=False, link_target=True):
        if re.match(r'^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)', href) or '?' in href.partition('#')[0]:
            return href
        path, separator, fragment = href.partition('#')
        logical_path = unquote(path) if link_target else path
        if not path:
            original = source
        elif root_relative or path.startswith('/'):
            original = posixpath.normpath(logical_path.lstrip('/'))
        else:
            original = posixpath.normpath(posixpath.join(posixpath.dirname(source), logical_path))
        target = renamed_path(original, old, new)
        if target != original and path:
            if path.startswith('/'):
                target = '/' + target
            elif not root_relative:
                target = posixpath.relpath(target, posixpath.dirname(renamed_path(source, old, new)))
                if not link_target and path.startswith('./') and not target.startswith('../'):
                    target = './' + target
            path = quote(target, safe='/._-') if link_target else target
        exact = anchor.fullmatch(unquote(fragment) if link_target else fragment)
        if exact and old_anchor != new_anchor:
            fragment = new_anchor + exact[1]
            if link_target:
                fragment = quote(fragment, safe='._-')
        return path + separator + fragment

    def token(match):
        if match[1]:
            ticks = match[1]
            value = match[0][len(ticks):-len(ticks)]
            path, _, fragment = value.partition('#')
            if (path.startswith(('mathematics/', '../', './')) and ' ' not in path
                    or not path and anchor.fullmatch(fragment)):
                updated = destination(value, root_relative=path.startswith('mathematics/'), link_target=False)
                return ticks + updated + ticks
        elif match[2]:
            raw = match[3]
            updated = destination(raw.strip('<>'))
            return match[2] + ('<' + updated + '>' if raw.startswith('<') else updated)
        return match[0]

    result = []
    for i, (line, active) in enumerate(zip(raw_lines, visible(text)), 1):
        location = {'path': source, 'line': i}
        if i <= front_matter_end and line.startswith('source_material:'):
            if mention.search(unquote(line)):
                excluded.append(location)
        else:
            if any(mention.search(unquote(uri[0])) for uri in origin.finditer(line)):
                excluded.append(location)
        if active and not (i <= front_matter_end and line.startswith('source_material:')):
            line = MARKDOWN_TOKEN.sub(token, line)
            if (entry := declaration.fullmatch(line)) and (exact := anchor.fullmatch(entry[2])) and old_anchor != new_anchor:
                line = entry[1] + new_anchor + exact[1] + entry[3]
            prose = MARKDOWN_TOKEN.sub(lambda m: '' if m[2] or m[0].startswith('<!--') else m[0], line)
            if key.search(origin.sub('', prose)):
                bare.append(location)
        result.append(line)
    return ''.join(result)


def pdf_folder(root):
    entrance = ordinary(root, 'mathematics/literature') / 'pdf'
    if entrance.is_junction():
        target = Path(os.readlink(entrance).removeprefix('\\\\?\\'))
        require(target.is_absolute(), 'The source junction needs an absolute target.')
        folder = ordinary(Path(target.anchor), target.relative_to(target.anchor)).resolve(strict=True)
        require(not folder.is_relative_to(root) and not root.is_relative_to(folder),
                'The source junction must lead to a separate private directory.')
        require(folder.is_dir(), 'The source junction target must be a directory.')
        return folder
    folder = ordinary(root, PDF)
    require(not folder.exists() or folder.is_dir(), 'The source entrance must be a directory.')
    return folder


def plan_moves(folder, logical_base, old, new):
    moves = []
    entries = sorted(folder.iterdir(), key=lambda path: path.name) if folder.is_dir() else []
    for source in entries:
        logical = logical_base + '/' + source.name
        renamed = renamed_path(logical, old, new)
        if logical != renamed:
            moves.append((source, folder / posixpath.basename(renamed), logical, renamed))
    return moves


def check_moves(moves):
    for source, target, logical, renamed in moves:
        ordinary(source.parent, source.name)
        directory = logical.startswith(AUDITS + '/') or not source.suffix
        require(source.is_dir() if directory else source.is_file(), f'Unexpected source entry type: {logical}')
        require(not any(item.name.casefold() == target.name.casefold() and item.name != source.name
                        for item in source.parent.iterdir()), f'Rename target already exists: {renamed}')
        if source.is_dir():
            for parent, directories, files in source.walk():
                for child in (*directories, *files):
                    ordinary(parent, child)


def move_file(source, target):
    if source.name.casefold() != target.name.casefold():
        require(not target.exists(), f'Rename target already exists: {target.name}')
        source.rename(target)
        return
    temporary = source.with_name('.key-rename-' + uuid4().hex)
    source.rename(temporary)
    try:
        require(not target.exists(), f'Rename target already exists: {target.name}')
        temporary.rename(target)
    except (OSError, ValueError):
        if not source.exists():
            temporary.rename(source)
        raise


def public_inputs(root):
    math = ordinary(root, 'mathematics')
    if math.is_dir():
        for folder, directories, files in math.walk():
            directories[:] = sorted(name for name in directories if name not in SKIP
                                     and not protected((folder / name).relative_to(root).as_posix())
                                     and (folder / name).relative_to(root).as_posix().casefold() != PDF
                                     and not (folder / name).is_junction() and not (folder / name).is_symlink())
            for name in sorted(files):
                file = folder / name
                if (Path(name).suffix in {'.md', '.tex'} or name == 'references.bib') and not native_j_file(
                        file.relative_to(root).as_posix()):
                    yield file
    yield from sorted(root.glob('*.md'))
    yield from (path for path in folder_files(ordinary(root, 'repository')) if path.suffix == '.md')


def rename(root, old, new, *, apply=False, rename_pdf=False, wait=30):
    require(re.fullmatch(SOURCE_KEY, old) and re.fullmatch(SOURCE_KEY, new) and old != new,
            'Choose two different citation keys.')
    with locked(root, wait) if apply else nullcontext():
        config_path = ordinary(root, CONFIG)
        config = read_json(config_path)
        counters = config.get('material_next')
        require(isinstance(counters, dict), 'Expected material_next in repository/config.json.')
        prefix = f'U/{old}/'
        renamed_counters = {f'U/{new}/' + name[len(prefix):] if name.startswith(prefix) else name: value
                            for name, value in counters.items()}
        require(len({name.casefold() for name in renamed_counters}) == len(counters),
                'The receiving material_next namespace already exists.')
        moves = [entry for base in (AUDITS, CONTENTS)
                 for entry in plan_moves(ordinary(root, base), base, old, new)]
        originals = plan_moves(pdf_folder(root), PDF, old, new)
        if rename_pdf:
            moves.extend(originals)
        check_moves(moves)
        edits, excluded, bare, bib_keys = {}, [], [], set()
        for file in public_inputs(root):
            relative = file.relative_to(root).as_posix()
            if protected(relative):
                continue
            data = ordinary(root, relative).read_bytes()
            text = data.decode('utf-8')
            try:
                if file.name == 'references.bib':
                    updated = bibliography(text, old, new, bib_keys)
                elif file.suffix == '.tex':
                    updated = citations(text, old, new)
                    for i, line in enumerate(updated.splitlines(), 1):
                        if re.search(rf'(?<![A-Za-z0-9+_-]){re.escape(old)}(?![A-Za-z0-9+_-])', line):
                            bare.append({'path': relative, 'line': i})
                else:
                    updated = markdown(text, relative, old, new, excluded, bare)
            except ValueError as error:
                raise ValueError(f'{relative}: {error}') from error
            if updated != text:
                edits[file] = updated.encode('utf-8')
        require(old not in bib_keys or not any(key != old and key.casefold() == new.casefold() for key in bib_keys),
                f'Bibliography key already exists: {new}')
        mention = key_mentions(old)
        for file in folder_files(ordinary(root, 'intake')):
            relative = file.relative_to(root).as_posix()
            if file.suffix == '.json' and not protected(relative):
                for i, line in enumerate(ordinary(root, relative).read_text(encoding='utf-8-sig').splitlines(), 1):
                    if mention.search(unquote(line)):
                        excluded.append({'path': relative, 'line': i})
        config_changed = renamed_counters != counters
        if apply:
            for file, data in edits.items():
                replace(ordinary(root, file.relative_to(root)), data)
            for source, target, _, _ in moves:
                move_file(source, target)
            if config_changed:
                config['material_next'] = renamed_counters
                write_json(config_path, config)
        return dict(applied=apply, updated=[p.relative_to(root).as_posix() for p in edits]
                    + ([CONFIG] if config_changed else []),
                    renames=[{'from': a, 'to': b} for _, _, a, b in moves],
                    pdf=[entry[2] for entry in originals],
                    excluded=excluded, bare=bare)


def main():
    parser = command(__doc__)
    parser.add_argument('--old', required=True)
    parser.add_argument('--new', required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--rename-pdf', action='store_true')
    parser.add_argument('--wait', type=float, default=30)
    args = parser.parse_args()
    try:
        result = rename(args.root.resolve(), args.old, args.new, apply=args.apply,
                        rename_pdf=args.rename_pdf, wait=args.wait)
        print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
