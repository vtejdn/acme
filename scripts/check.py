#!/usr/bin/env python3
"""Check selected repository files for finite structural defects."""

from datetime import date, datetime
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit

from acme.markdown import (CODE_SPAN, SIMPLE_LINK, anchors, decision_links, decisions, fields, header,
                           local, locator, protected, section, source_path, table, visible)
from acme.names import KEY, address, home, native_j_file, registered
from acme.storage import command, ordinary, read_json, require


SKIP = ('mathematics/literature/pdf', 'mathematics/computations/outputs')
SCAN_LOCAL = ('.tmp', 'profiles', 'execution')
LINKS = re.compile(r'\]\(\s*(?:<([^>\r\n]+)>|([^\s()]+))|^ {0,3}\[[^]]+\]:\s*(?:<([^>\r\n]+)>|([^\s]+))')
STATES = {'C': {'open', 'proved', 'refuted'},
          'T': {'proposed', 'active', 'paused', 'blocked', 'completed', 'retired'}}


def beneath(path, prefix):
    canonical = '/'.join(part.rstrip(' .').casefold() for part in path.split('/'))
    return canonical == prefix or canonical.startswith(prefix + '/')


def skipped(path):
    return protected(path) or any(beneath(path, p) for p in SKIP)


def selected_files(root, paths):
    for selected in paths or ('mathematics', 'repository'):
        path = Path(selected)
        if path.is_absolute():
            path = path.relative_to(root)
        relative = path.as_posix()
        require(not protected(relative), f'Protected path: {relative}')
        if skipped(relative):
            continue
        path = ordinary(root, path)
        if not paths and not path.exists():
            continue
        if not path.is_dir():
            yield relative
            continue
        for folder, directories, files in path.walk():
            parent = folder.relative_to(root).as_posix()
            suffixes = {'.md', '.json'} if beneath(parent, 'repository') else {'.md'}
            directories[:] = sorted(d for d in directories
                                    if not skipped((PurePosixPath(parent) / d).as_posix())
                                    and not any(beneath((PurePosixPath(parent) / d).as_posix(), p) for p in SCAN_LOCAL)
                                    and not (folder / d).is_junction())
            for name in sorted(files):
                item = PurePosixPath(parent, name)
                if item.suffix.lower() in suffixes and not skipped(item.as_posix()) and not native_j_file(item):
                    yield item.as_posix()


def private_links(path, lines):
    for line in lines:
        line = re.sub(CODE_SPAN, '', line)
        for match in LINKS.finditer(line):
            href = next(value for value in match.groups() if value is not None)
            parts = urlsplit(href)
            if not parts.scheme and not parts.netloc:
                target = unquote(parts.path).replace('\\', '/')
                target = target.lstrip('/') if target.startswith('/') else posixpath.join(posixpath.dirname(path), target)
                require(not protected(posixpath.normpath(target)), f'Public link to a protected path: {href}')


def target(root, reference):
    path, fragment = reference
    if path.startswith('acme-source:'):
        original = source_path(path)
        require(not beneath(original, SKIP[1]), f'Declared input in generated outputs: {original}')
        return
    require(not beneath(path, SKIP[1]), f'Declared input in generated outputs: {path}')
    if beneath(path, SKIP[0]):
        return
    require(not protected(path), f'Protected target: {path}')
    file = ordinary(root, path)
    require(file.is_file(), f'Missing declared target: {path}')
    if fragment and file.suffix == '.md' and not native_j_file(path):
        require(anchors(list(visible(file.read_text(encoding='utf-8-sig'))), fragment) == 1,
                f'Missing or ambiguous declared anchor: {path}#{fragment}')


def calendar(value):
    if re.fullmatch(r'[0-9]{4}(?:-[0-9]{2}(?:-[0-9]{2})?)?', value):
        date.fromisoformat(value + {4: '-01-01', 7: '-01', 10: ''}[len(value)])
    else:
        require(re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}', value),
                f'Invalid decision date: {value}')
        datetime.fromisoformat(value)


def check_decisions(root, path, ident, provenance, lines):
    kind = ident[0]
    current = decision_links(path, ident, lines, provenance)
    if current:
        target(root, current)
    records = decisions(kind, lines)
    if current and not current[0].startswith('acme-source:'):
        chosen = records if path == current[0] else decisions(
            kind, header(ordinary(root, current[0]).read_text(encoding='utf-8-sig'))[1])
        require(current[1] in chosen, 'Current does not select a declared decision.')
    for names, relations in records.values():
        required = {'date', 'status', 'reason', 'authority'} if kind == 'T' else {'date', 'status'}
        require(names.keys() <= {'date', 'status', 'reason', 'authority'}
                and required <= names.keys() and all(names.values()), 'Invalid or retired decision field.')
        calendar(names['date'])
        require(names['status'] in STATES[kind], f'Invalid decision status: {names["status"]}')
        for role, value, scope in relations:
            require(role in {'statement', 'contract', 'argument', 'support', 'dependency', 'review'}
                    and scope, f'Invalid decision relation: {role}')
            target(root, locator(path, value))
    if kind == 'T':
        coordination = fields(section(lines, 'Task coordination'))
        if coordination == {'task-type': 'joint'}:
            return
        require(coordination.keys() <= {'joint-task'}, 'Invalid Task coordination.')
        if coordination:
            ref = locator(path, coordination['joint-task'])
            require(ref[1] and ref[0] != path and address(ref[0])[0] == 'T', 'Invalid joint-task locator.')
            target(root, ref)


def check_execution(root, path, lines):
    match = re.fullmatch(rf'execution/({KEY})_E_([A-Z][0-9]{{4,}})\.md', path)
    record = fields(lines)
    require(match and {'task', 'state'} <= record.keys() <= {
        'task', 'state', 'threshold_percent', 'baseline_percent', 'limit_percent', 'window', 'account', 'bucket'},
        'Invalid execution path or Field/Value table.')
    require(record['state'] in {'not-running', 'running', 'stopped', 'ended'}, 'Invalid execution state.')
    value = record['task']
    ref = locator(path, value) if SIMPLE_LINK.fullmatch(value) else local('', value)
    ident = address(ref[0])
    require(ident[:3] == ('T', match[1], None) and ident[3] == f'{match[1]}_T_{match[2]}'
            and re.fullmatch(r'decision-[a-z0-9-]+', ref[1]), 'Execution needs its exact same-family Task decision.')
    target(root, ref)
    for name in record.keys() & {'threshold_percent', 'limit_percent', 'baseline_percent'}:
        require(0 <= float(record[name]) <= 100, f'Invalid execution percentage: {name}')


def check_file(root, path):
    file = ordinary(root, path)
    require(file.is_file(), f'Missing selected file: {path}')
    item = PurePosixPath(path)
    if item.suffix.lower() != '.md':
        if item.suffix.lower() == '.json':
            read_json(file)
        return
    if native_j_file(item):
        return
    text = file.read_text(encoding='utf-8-sig')
    lines = list(visible(text))
    if path.startswith('execution/'):
        check_execution(root, path, lines)
        return
    if path.startswith(('mathematics/', 'repository/')):
        private_links(path, lines)
    if not any(home(kind) in item.parents for kind in 'CTSRLDUJ'):
        return
    if item.name.casefold() in {'index.md', 'readme.md'} and not (home('J') in item.parents and item.name == 'readme.md'):
        return
    ident = address(path)
    kind, author, origin, _, _, _ = ident
    provenance, lines = header(text)
    require(provenance['author'] == author and provenance.get('source_repository') == origin,
            'Author or original repository does not match the path.')
    registered(root, author, origin, kind)
    if kind in 'CT':
        check_decisions(root, path, ident, provenance, lines)
    if kind == 'R':
        for finding, relationship in table(section(lines, 'Review relationships'), 'Review', 'Relationship'):
            require(relationship in {'self-reviewed', 'independently reviewed', 'unknown'}, 'Invalid Review relationship.')
            target(root, locator(path, finding))
        for finding, inspected, scope in table(section(lines, 'Review bindings'), 'Review', 'Target', 'Scope'):
            require(scope, 'Missing Review binding scope.')
            target(root, locator(path, finding))
            target(root, locator(path, inspected))
    if kind in 'CTRL':
        for line in section(lines, 'Inputs'):
            if match := SIMPLE_LINK.match(line.strip().removeprefix('- ')):
                target(root, locator(path, match[0]))
    if kind == 'S':
        route = fields(section(lines, 'Route'))
        if 'parent' in route:
            target(root, locator(path, route['parent']))
        for selected_task, _ in table(section(lines, 'Task associations'), 'Task', 'Scope'):
            target(root, locator(path, selected_task))


def main():
    parser = command(__doc__)
    parser.add_argument('paths', nargs='*')
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        read_json(ordinary(root, 'repository/config.json'))
    except (OSError, ValueError) as error:
        print(json.dumps(dict(checked=0, errors=[str(error)])))
        return 2
    errors, paths, seen = [], set(), set()
    selections = [(path,) for path in args.paths] or [()]
    for selected in selections:
        try:
            paths.update(selected_files(root, selected))
        except (OSError, ValueError) as error:
            errors.append(str(error))
    for path in sorted(paths):
        try:
            require(path.casefold() not in seen, 'Case-insensitive path collision.')
            seen.add(path.casefold())
            check_file(root, path)
        except (OSError, ValueError, TypeError) as error:
            errors.append(f'{path}: {error}')
    print(json.dumps(dict(checked=len(paths), errors=errors), ensure_ascii=False))
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
