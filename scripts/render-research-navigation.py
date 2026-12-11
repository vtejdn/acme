"""Regenerate the three derived research indexes from local declarations."""

from functools import lru_cache
from html import escape
import json
import posixpath
import re
import sys
from urllib.parse import quote

from acme.markdown import (CODE_SPAN, HEADING, SIMPLE_LINK, anchors, decision_links, decisions, fields,
                           header, locator, section, source_path, table)
from acme.names import address, home, native_j_file, registry
from acme.storage import command, locked, ordinary, replace, require


CELL_LITERALS = re.compile(CODE_SPAN + r'|\$\$.*?\$\$|(?<!\\)\$(?!\$).*?(?<!\\)\$')


def cell(value):
    def prose(text):
        return (escape(text, quote=False).replace('|', '&#124;')
                .replace('[', '&#91;').replace(']', '&#93;'))

    text = str(value)
    segments, start = [], 0
    for literal in CELL_LITERALS.finditer(text):
        segments.append(prose(text[start:literal.start()]))
        segments.append(re.sub(r'(?<!\\)\|', lambda _: r'\|', literal[0]))
        start = literal.end()
    segments.append(prose(text[start:]))
    return ''.join(segments)


def link(index, label, ref):
    path, anchor = ref
    if native_j_file(path):
        address = path + ('#' + anchor if anchor else '')
        fence = '`'
        while fence in address:
            fence += '`'
        return fence + ' ' + address.replace('|', r'\|') + ' ' + fence
    href = path if path.startswith('acme-source:') else quote(posixpath.relpath(path, posixpath.dirname(index)), safe='/._-')
    return '[' + cell(label) + '](' + href + ('#' + quote(anchor) if anchor else '') + ')'


def row(values):
    return '| ' + ' | '.join(values) + ' |'


def columns(names):
    return [row(names), row(['---'] * len(names))]


def material_name(family, version):
    return f'{family}_v{version}' if version else family


def material_paths(root, kind):
    directory = ordinary(root, home(kind))
    return sorted(item.relative_to(root).as_posix() for item in directory.glob('*.md')
                  if item.name not in {'readme.md', 'index.md'})


class Document:
    def __init__(self, path, text):
        self.path = path
        self.identity = address(path)
        self.kind, self.author, self.origin, self.family, _, self.version = self.identity
        self.name = material_name(self.family, self.version)
        self.header, self.lines = header(text)
        require(self.header['author'] == self.author and self.header.get('source_repository') == self.origin,
                f'Author or original repository does not match the path: {path}')
        titles = [h[2] for line in self.lines if (h := HEADING.fullmatch(line)) and h[1] == '#']
        require(len(titles) == 1, f'Expected one material title: {path}')
        self.title = titles[0]

    def rows(self, name, *names):
        return table(section(self.lines, name), *names)

    def ref(self, text):
        return locator(self.path, text)


def review_rows(index, load, claim, choice, finding):
    prefix = [claim, choice, link(index, finding[1] or 'Whole account', finding)]
    if finding[0].startswith('acme-source:'):
        prefix[-1] = 'Source only: ' + prefix[-1]
        return [row(prefix + ['Unavailable source finding', 'Unavailable', 'Unavailable'])]
    review = load(finding[0])
    require(not finding[1] or anchors(review.lines, finding[1]) == 1, f'Missing selected finding: {finding}')
    relationship = next((value for ref, value in review.rows('Review relationships', 'Review', 'Relationship')
                         if SIMPLE_LINK.fullmatch(ref) and review.ref(ref) == finding), 'Not declared')
    bound = [(review.ref(target), scope) for ref, target, scope in review.rows('Review bindings', 'Review', 'Target', 'Scope')
             if SIMPLE_LINK.fullmatch(ref) and review.ref(ref) == finding]
    rows = []
    for target, scope in bound:
        source = 'Source only: ' if target[0].startswith('acme-source:') else ''
        rows.append(row(prefix + [cell(relationship), source + link(index, '#'.join(target).rstrip('#'), target),
                                  cell(scope)]))
    return rows or [row(prefix + [cell(relationship), 'Not declared', 'Not declared'])]


def decision_index(index, kind, paths, load, routes, repositories):
    title = 'Claim' if kind == 'C' else 'Task'
    lines = [f'# {title} Navigation', '',
             'Derived from supplied material revisions and their explicit selections.',
             'Status belongs to the exact selected decision; original lineage and acquisition remain separate facts.', '']
    lines += columns(['Family and entrance', 'Title', 'Author', 'Original repository', 'Selected decision',
                      'Status', 'Statement or contract', 'Current argument', 'Review evidence'])
    families = {}
    for path in paths:
        doc = load(path)
        families.setdefault(doc.family, []).append(doc)
    findings, participants, history, outside = [], [], [], []
    for family, versions in families.items():
        versions.sort(key=lambda doc: doc.version)
        doc = versions[-1]
        current = decision_links(doc.path, doc.identity, doc.lines, doc.header)
        entrance = link(index, family, (doc.path, ''))
        choice = link(index, current[1], current) if current else 'Not selected'
        refs = {role: [] for role in ('statement', 'contract', 'argument', 'review')}
        status = 'Not selected'
        if current:
            status = 'Source decision outside acquired scope'
            if not current[0].startswith('acme-source:'):
                owner = load(current[0])
                selected = decisions(kind, owner.lines)
                require(current[1] in selected and anchors(owner.lines, current[1]) == 1,
                        f'Missing or ambiguous selected decision: {current}')
                data, relations = selected[current[1]]
                status = data['status']
                for role, value, scope in relations:
                    ref = owner.ref(value)
                    external = ref[0].startswith('acme-source:')
                    if external:
                        outside.append(row([cell(family), cell(role), link(index, 'Original source', ref), cell(scope)]))
                    if role in refs:
                        refs[role].append(('Source only: ' if external else '') + link(index, scope, ref))
                    if kind == 'C' and role == 'review':
                        findings.extend(review_rows(index, load, entrance, choice, ref))
        origin = repositories.get(doc.origin, {}).get('name', doc.origin) if doc.origin else 'Local original'
        lines.append(row([entrance, cell(doc.title), cell(doc.author), cell(origin), choice, cell(status),
                          '<br>'.join(refs['statement' if kind == 'C' else 'contract']) or 'Unavailable',
                          '<br>'.join(refs['argument']) or 'Not selected',
                          '<br>'.join(refs['review']) or 'Not selected']))
        if joint := fields(section(doc.lines, 'Task coordination')).get('joint-task'):
            ref = doc.ref(joint)
            strategies = [link(index, route.family, (route.path, '')) for route, data in routes
                          if any(address(task[0])[3] == family for task, _ in data['tasks'])]
            participants.append(row([link(index, load(ref[0]).name, ref), link(index, doc.name, (doc.path, '')),
                                     cell(doc.author),
                                     '<br>'.join(strategies) or 'No strategies supplied in this view']))
        for old in versions:
            fixed = [link(index, anchor, (old.path, anchor)) for anchor in decisions(kind, old.lines)]
            history.append(row([cell(family), link(index, f'v{old.version}', (old.path, '')), '<br>'.join(fixed) or 'None']))
    if not families:
        lines += ['', f'No {title.lower()} materials were supplied.']
    if kind == 'C':
        lines += ['', '## Selected Review Findings', '',
                  'Relationships and checked scopes are declared by each selected finding; no aggregate review grade or proof verdict is inferred.', '']
        lines += columns(['Claim', 'Current decision', 'Selected finding', 'Declared relationship', 'Reviewed input', 'Declared scope'])
        lines += findings or ['', 'No review evidence is selected in the supplied Claim decisions.']
    else:
        lines += ['', '## Joint Tasks and Participation', '',
                  'Derived from the supplied individual Tasks\' exact joint-task declarations.',
                  'Omitted participants are not asserted absent; no lifecycle or execution state propagates.', '']
        lines += columns(['Adopted joint contract', 'Individual Task', 'Human', 'Strategy entrance'])
        lines += participants or ['', 'No participation declarations in the supplied Tasks.']
    lines += ['', '## Fixed History', '',
              'Retained fixed decisions keep their exact scope; history is navigation, not a new selection.', '']
    lines += columns(['Family', 'Material version', 'Decisions']) + history
    if outside:
        lines += ['', '## Unacquired Source Inputs', ''] + columns(['Family', 'Role', 'Original input', 'Scope']) + outside
    return lines


def strategy_index(index, routes, feedback, load):
    by_path = {doc.path: data for doc, data in routes}

    def ancestry(doc):
        chain = [doc.path]
        parent = by_path[doc.path]['parent']
        while parent:
            require(parent[0] in by_path and parent[0] not in chain and parent[1]
                    and anchors(load(parent[0]).lines, parent[1]) == 1, f'Invalid route parent: {parent}')
            chain.append(parent[0])
            parent = by_path[parent[0]]['parent']
        return tuple(reversed(chain))

    def entry(doc, data, scope):
        chain = ancestry(doc)
        ref = data['parent']
        context = 'Root' if ref is None else ('Parent: ' if ref[0] in scope else 'Parent outside this view: ') + link(index, load(ref[0]).family, ref)
        return ['&#8627; ' * (len(chain) - 1) + link(index, doc.family, (doc.path, '')),
                cell(doc.title), cell(doc.author), cell(data.get('disposition', 'Not stated')),
                cell(data.get('priority', 'Not stated'))], context

    output = ['# Strategy Navigation', '', 'Derived from explicit material relationships.',
              'Route materials own their disposition and priority.',
              'An association to a historical Task contract does not establish applicability to a changed contract.',
              'Navigation does not authorize execution, select evidence or reopen a Task.',
              'Hierarchy and reverse child listings include only the supplied routes; omitted children are not asserted absent.',
              'Each Task entrance includes only that route\'s explicit Task associations.', '']
    groups, unassociated = {}, []
    for doc, data in sorted(routes, key=lambda route: ancestry(route[0])):
        for ref, scope in data['tasks']:
            task = load(ref[0])
            require(task.kind == 'T' and (not ref[1] or anchors(task.lines, ref[1]) == 1), f'Invalid route Task: {ref}')
            groups.setdefault(task.family, []).append((doc, data, ref, scope))
        if not data['tasks']:
            unassociated.append((doc, data))
    head = ['Route', 'Title', 'Author', 'Disposition', 'Priority']
    if not groups:
        output += ['No explicit Task-to-route associations in the supplied materials.', '']
    for family, entries in sorted(groups.items()):
        output += [f'<a id="task-{family.lower()}"></a>', '## ' + cell(family), '']
        output += columns(head + ['Exact Task contract', 'Association scope', 'Organization'])
        scope = {doc.path for doc, _, _, _ in entries}
        for doc, data, ref, detail in entries:
            values, context = entry(doc, data, scope)
            task = load(ref[0])
            output.append(row(values + [link(index, task.name + ': ' + task.title, ref), cell(detail), context]))
        output.append('')
    if unassociated:
        output += ['## Other Supplied Routes and Source Context', '',
                   'No local Task association is inferred from a parent or from a captured source assertion.', '']
        output += columns(head + ['Organization'])
        for doc, data in unassociated:
            values, context = entry(doc, data, {item.path for item, _ in unassociated})
            output.append(row(values + [context]))
        output.append('')
    if feedback:
        output += ['## Feedback and Derived Routes', '', 'These are the contributor\'s stated relationships and scopes.',
                   'The responsible records establish any source-author endorsement, adoption or change to the source route\'s disposition.',
                   'Treat a received original as a separate source even when its author is the local operator.', '']
        output += columns(['Contribution', 'Title', 'Author', 'Relation', 'Exact source formulation', 'Source author', 'Scope'])
        for doc, relation, ref, scope in sorted(feedback, key=lambda x: (x[2], x[0].path, x[1])):
            if ref[0].startswith('acme-source:'):
                _, author, _, family, _, version = address(source_path(ref[0]))
                source_title = material_name(family, version) + ' (external source)'
            else:
                source = load(ref[0])
                require(not ref[1] or anchors(source.lines, ref[1]) == 1, f'Missing feedback anchor: {ref}')
                author, source_title = source.author, source.name + ': ' + source.title
            output.append(row([link(index, doc.name, (doc.path, '')), cell(doc.title), cell(doc.author),
                               cell(relation), link(index, source_title, ref), cell(author), cell(scope)]))
    return output


def render(root, wait=30):
    @lru_cache(maxsize=None)
    def load(path):
        address(path)
        return Document(path, ordinary(root, path).read_text(encoding='utf-8-sig'))

    with locked(root, wait):
        routes, feedback = [], []
        for kind in 'SL':
            for path in material_paths(root, kind):
                doc = load(path)
                if kind == 'S':
                    data = fields(section(doc.lines, 'Route'))
                    data['parent'] = doc.ref(data['parent']) if 'parent' in data else None
                    data['tasks'] = [(doc.ref(ref), scope) for ref, scope in doc.rows('Task associations', 'Task', 'Scope')]
                    routes.append((doc, data))
                if not doc.origin:
                    feedback.extend((doc, relation, doc.ref(ref), scope)
                                    for relation, ref, scope in doc.rows('Feedback and lineage', 'Relation', 'Source', 'Scope'))
        repositories = registry(root, 'repositories', 'repositories')
        outputs = {}
        for kind in 'CT':
            index = (home(kind) / 'index.md').as_posix()
            outputs[index] = decision_index(index, kind, material_paths(root, kind), load, routes, repositories)
        index = (home('S') / 'index.md').as_posix()
        outputs[index] = strategy_index(index, routes, feedback, load)
        updated = []
        for index, lines in outputs.items():
            path = ordinary(root, index)
            data = ('\n'.join(lines).rstrip() + '\n').encode('utf-8')
            if not path.exists() or path.read_bytes() != data:
                path.parent.mkdir(parents=True, exist_ok=True)
                replace(path, data)
                updated.append(index)
    return updated


def main():
    parser = command(__doc__)
    parser.add_argument('--wait', type=float, default=30)
    args = parser.parse_args()
    try:
        print(json.dumps({'updated': render(args.root.resolve(), args.wait)}))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
