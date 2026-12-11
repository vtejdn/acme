"""Read the bounded Markdown structures used by the local tools."""

import posixpath
import re
from urllib.parse import unquote, urlsplit

from .names import KEY, REPO, address
from .storage import require


HEADING = re.compile(r'^ {0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$')
SIMPLE_LINK = re.compile(r'\[[^\[\]\r\n]+\]\(([^()<>\s]+)\)')
ANCHOR = re.compile(r'''^ {0,3}<a id=["']([^"']+)["']></a>\s*$''')
BLOCK = re.compile(r'^ {0,3}</?(?:article|aside|blockquote|details|div|footer|h[1-6]|header|'
                   r'li|main|nav|ol|p|section|summary|table|tbody|td|th|thead|tr|ul)(?=\s|/?>|$)', re.I)
CODE_SPAN = r'(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)'
INLINE = re.compile(CODE_SPAN + r'|<!--.*?(?P<end>-->|$)')


def visible(text):
    """Keep actual block positions and omit literals and comments."""
    closing = None
    lines = text.splitlines()

    def comment(match):
        nonlocal closing
        if match[1]:
            return match[0]
        if not match['end']:
            closing = re.compile('-->')
        return ''

    for i, line in enumerate(lines):
        if closing:
            if closing.search(line):
                closing = None
            yield ''
            continue
        fence = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence and (fence[1][0] == '~' or '`' not in fence[2]):
            marker = fence[1]
            closing = re.compile(r'^ {0,3}' + re.escape(marker[0]) + '{' + str(len(marker)) + r',}\s*$')
            yield ''
            continue
        literal = re.match(r'^ {0,3}<(pre|script|style|textarea)(?:\s|>)', line, re.I)
        if literal:
            end = re.compile(r'</' + literal[1] + r'\s*>', re.I)
            if not end.search(line):
                closing = end
            yield ''
            continue
        if BLOCK.match(line):
            closing = re.compile(r'^\s*$')
            yield ''
            continue
        inline = re.match(r'^ {0,3}(`{1,2})(?!`)(.*)$', line)
        if inline:
            end = re.compile(r'(?<!`)' + inline[1] + r'(?!`)')
            if not end.search(inline[2]):
                for tail in lines[i + 1:]:
                    if not tail.strip():
                        break
                    if end.search(tail):
                        closing = end
                        break
                if closing:
                    yield ''
                    continue
        yield '' if re.match(r'^( {4}|\t)', line) else INLINE.sub(comment, line)


def section(lines, name, level=2):
    hits = [i for i, line in enumerate(lines) if (heading := HEADING.fullmatch(line))
            and len(heading[1]) == level and heading[2] == name]
    require(len(hits) <= 1, f'Repeated section: {name}')
    if not hits:
        return []
    start = hits[0] + 1
    end = next((i for i in range(start, len(lines)) if (h := HEADING.fullmatch(lines[i]))
                and len(h[1]) <= level), len(lines))
    return lines[start:end]


def table(lines, *columns):
    def cells(line):
        return tuple(cell.strip() for cell in re.split(r'(?<!\\)\|', line.strip().strip('|')))

    rows = None
    for i, line in enumerate(lines[:-1]):
        if not line.lstrip().startswith('|') or cells(line) != columns:
            continue
        separators = cells(lines[i + 1])
        if len(separators) != len(columns) or not all(re.fullmatch(r':?-{3,}:?', c) for c in separators):
            continue
        require(rows is None, f'Repeated table: {" / ".join(columns)}')
        rows = []
        for row in lines[i + 2:]:
            if not row.lstrip().startswith('|'):
                break
            data = cells(row)
            require(len(data) == len(columns), f'Invalid table row: {row}')
            rows.append(data)
    return rows or []


def fields(lines):
    rows = table(lines, 'Field', 'Value')
    result = dict(rows)
    require(len(result) == len(rows), 'Repeated Field/Value declaration.')
    return result


def header(text):
    first, separator, body = text.partition('\n---\n')
    require(first.startswith('---\n') and separator, 'Expected a leading scalar author header.')
    result = {}
    for line in first.splitlines()[1:]:
        match = re.fullmatch(r'(author|source_repository|source_material):[ \t]*(\S(?:.*\S)?)\s*', line)
        require(match and match[1] not in result, f'Invalid or repeated author header field: {line}')
        result[match[1]] = match[2]
    require(re.fullmatch(KEY, result.get('author', '')), 'Expected one scalar author.')
    return result, list(visible(body))


def slug(title):
    return re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-')


def anchors(lines, target):
    return sum(bool((h := HEADING.fullmatch(line)) and slug(h[2]) == target)
               or bool((a := ANCHOR.fullmatch(line)) and a[1] == target) for line in lines)


def protected(path):
    parts = tuple(p.rstrip(' .').casefold() for p in path.split('/'))
    return (any(p in {'.git', '.agents', '.codex', '.venv'} for p in parts)
            or parts[:2] == ('execution', 'runtime')
            or len(parts) >= 3 and parts[0] == 'profiles' and parts[2] in {'secrets', 'secrets.md'})


def local(source, href):
    path, _, fragment = href.partition('#')
    path = unquote(path)
    require(not path.startswith('/') and '\\' not in path, f'Expected relative Markdown path: {href}')
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), path)) if path else source
    require(target != '..' and not target.startswith('../') and not protected(target), f'Protected or unsafe target: {href}')
    return target, unquote(fragment)


def source_path(href):
    parts = urlsplit(href)
    commit, _, escaped = parts.path.removeprefix('/').partition('/')
    path = unquote(escaped)
    require(re.fullmatch(REPO, parts.netloc) and not parts.query
            and re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', commit)
            and all(part not in {'', '.', '..'} for part in path.split('/'))
            and '\\' not in path and ':' not in path and not protected(path), 'Invalid original-source locator.')
    return path


def locator(source, value):
    match = SIMPLE_LINK.fullmatch(value)
    require(match, f'Expected one explicit Markdown target: {value}')
    href = match[1]
    if href.startswith('acme-source:'):
        source_path(href)
        uri, _, fragment = href.partition('#')
        return uri, unquote(fragment)
    require(not urlsplit(href).scheme, f'Expected a repository or original-source locator: {href}')
    return local(source, href)


def decision_links(path, identity, lines, provenance):
    kind, _, origin, family, _, version = identity
    current = [line.strip() for line in section(lines, 'Current assessment' if kind == 'C' else 'Current decision')
               if line.strip()]
    require(len(current) == 1 or (not current and kind == 'C'), f'Invalid current {kind} selector.')
    if not current:
        return None
    target, anchor = locator(path, current[0])
    require(re.fullmatch(r'decision-[a-z0-9-]+', anchor), 'Current needs an exact decision anchor.')
    if target.startswith('acme-source:'):
        source = urlsplit(target)
        actual = address(source_path(target))
        owner = address(provenance.get('source_material', ''))
        require(source.netloc == origin and actual[0] == owner[0] == kind
                and actual[3] == owner[3] and actual[5] <= owner[5], 'Current names a different original family or future version.')
    else:
        actual = address(target)
        require(actual[3] == family and actual[5] <= version, 'Current names another family or future version.')
    return target, anchor


def decisions(kind, lines):
    history = section(lines, 'Assessment history' if kind == 'C' else 'Lifecycle and completion')
    result = {}
    for line in history:
        if not (match := re.fullmatch(r' {0,3}### Decision ([A-Za-z0-9-]+)\s*', line)):
            continue
        key = 'decision-' + match[1].lower()
        require(key not in result, f'Repeated decision anchor: {key}')
        block = section(history, 'Decision ' + match[1], 3)
        result[key] = (fields(block), table(block, 'Relation', 'Target', 'Scope'))
    return result
