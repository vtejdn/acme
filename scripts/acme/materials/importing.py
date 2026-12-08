"""Explicit own-content import with agent-chosen forward dependencies.

Preparation inputs and source correspondence are transient. Ordinary local
contents are the only own-content result; foreign branches use actual intake.
"""
import os
from pathlib import Path, PurePosixPath

from . import documents, identity as names, discovery, tasks
from ..core import repository as r, identity as humans, links
from ..core.publication import Batch, Preparation


def material_identity(path):
    try:
        return names.parse(path)
    except ValueError:
        return None


def _authored_entrance(path, ident):
    return ident.kind != 'J' or path == 'mathematics/computations/programs/' + ident.name + '/readme.md'


def selected(plan):
    """Traverse only explicit necessary edges; never discover textual links."""
    r.require(isinstance(plan, dict) and isinstance(plan.get('entries'), list)
              and isinstance(plan.get('roots'), list) and plan['roots'],
              'Supply explicitly selected roots and prepared entries.')
    entries = {}
    for entry in plan['entries']:
        r.require(isinstance(entry, dict) and isinstance(entry.get('id'), str)
                  and entry['id'] and entry['id'] not in entries, 'Each selected entry needs one unique id.')
        entries[entry['id']] = entry
    seen, ordered = set(), []
    def visit(key):
        if key in seen:
            return
        r.require(key in entries, 'A required dependency needs an explicit entry or unavailable limitation: ' + str(key))
        seen.add(key)
        entry = entries[key]
        dependencies = entry.get('dependencies', [])
        r.require(isinstance(dependencies, list) and all(isinstance(item, str) for item in dependencies),
                  'Dependencies are an explicit list of necessary entry ids.')
        ordered.append(entry)
        for dependency in dependencies:
            visit(dependency)
    for root in plan['roots']:
        visit(root)
    return ordered


def _destination(repo, path, author):
    r.require(isinstance(path, str) and PurePosixPath(path).as_posix() == path,
              'Use a canonical explicit receiving file path.')
    target = r.safe_path(repo.root, path)
    relative = target.relative_to(r.paths.resolved_path(repo.root))
    if r.paths.private_file(path) or r.paths.private_file(relative):
        root = 'profiles/' + author + '/secrets'
        r.require((path == root + '.md' or path.startswith(root + '/'))
                  and relative.as_posix() == path
                  and (os.name != 'nt' or all(part.rstrip(' .') == part for part in relative.parts))
                  and not target.is_dir(),
                  'Use a canonical private file path in the importing human\'s own secrets home.')
        return True, None
    # Typed materials and profiles retain their actual human's homes;
    # the agent judges authority for explicitly selected document destinations.
    ident = material_identity(path)
    if ident:
        r.require(ident.author == author and ident.source_repository is None,
                  'Own import uses the actual local author, without an acquired identity.')
        if ident.kind not in 'UJ':
            from .write import HOMES
            r.require(PurePosixPath(path).parent.as_posix() == 'mathematics/' + HOMES[ident.kind],
                      'Use the selected kind\'s actual typed mathematical home.')
        elif ident.kind == 'J':
            r.require(path.startswith('mathematics/computations/programs/' + ident.name + '/')
                      or path.startswith(r.paths.COMPUTATION_OUTPUT_ROOT.as_posix() + '/' + ident.name + '/'),
                      'Native J files use their actual program or output home.')
    else:
        parts = PurePosixPath(path).parts
        source_note = (len(parts) == 5 and parts[:3] == ('mathematics', 'audits', 'literature')
                       and parts[4] == 'readme.md')
        if source_note:
            names.validate_source_key(parts[3])
        allowed = (path.startswith('profiles/' + author + '/')
                   or source_note
                   or any(path.startswith('mathematics/' + home + '/')
                          for home in ('manuscripts', 'presentations', 'talks')))
        r.require(allowed, 'Select the importing human\'s profile, an explicit document destination or a typed mathematical home.')
    return False, ident


def _source_author(path, raw, author, correspondence, ident, *, receiving_path=None, receiving=None):
    if (ident is None and receiving is not None
            and _authored_entrance(receiving_path, receiving)
            and raw.startswith((b'---\n', b'---\r\n', b'\xef\xbb\xbf---\n', b'\xef\xbb\xbf---\r\n'))):
        # Authored receiving entrances select these original author facts.
        # Native J children inherit their group's authored entrance;
        # their bytes and ordinary document metadata stay opaque here.
        # Receiving declarations use the current format, without a legacy reader.
        header, _body = documents.header_values(raw.decode('utf-8-sig'), known=False)
        r.require(not {'source_repository', 'source_material'} & header.keys(),
                  'Already-intaken content keeps its existing acquired identity.')
        r.require(header['author'] == author or correspondence.get(header['author']) == author,
                  'Establish the selected source author as the actual importing human; another author uses intake.')
    if ident:
        r.require(ident.source_repository is None,
                  'Already-intaken content keeps its existing acquired identity; reuse its actual local counterpart.')
        # A J child inherits its source entrance's author; it has no new author.
        source_name = ident.author
        if path.endswith('.md') and _authored_entrance(path, ident):
            header, _body = documents.header_values(raw.decode('utf-8-sig'), known=False)
            r.require(header['author'] == ident.author, 'Source path and actual single author disagree.')
            r.require(not {'source_repository', 'source_material'} & header.keys(),
                      'Already-intaken content keeps its existing acquired identity; reuse its actual local counterpart.')
            source_name = header['author']
        r.require(source_name == author or correspondence.get(source_name) == author,
                  'Establish the selected source author as the actual importing human; another author uses intake.')


def _source_task_type(path, raw):
    # Only the necessary coordination declaration is a source-format input;
    # old contracts and decisions need not pass the receiving document parser.
    _header, body = documents.header_values(raw.decode('utf-8-sig'), known=False)
    return tasks.declarations(path, documents.MarkdownInput(body))[0]


def _boundary(path, source_path, source, existing, prepared):
    """Prepare only explicitly selected local execution text, preserving an existing E."""
    from ..execution import records
    if existing is not None:
        return None
    r.require(isinstance(prepared, dict), 'Supply explicitly prepared execution text or exact edits.')
    original = ''
    if 'text' not in prepared:
        # Exact edits explicitly select these source bytes; ordinary Task import
        # and complete prepared text have no source-E read or handoff semantics.
        original = source.bytes(records.address(source_path)).decode('utf-8-sig')
    text = links.edit_text(original, prepared, context='execution boundary')
    fields = records.parse(path, text)
    r.require(fields['state'] != 'running', 'Import prepares only a non-running execution boundary.')
    return text.encode('utf8')


def import_content(repo, source_root, plan, *, author=None, timeout=30):
    author = author or repo.actor()
    humans.require_author(repo, author)
    source = Preparation(Path(source_root).resolve())
    batch = Batch(repo)
    batch.snapshots.append(source)
    for path in ('repository/config.json', 'repository/people.json'):
        batch.snapshot.watch(path)
    entries = selected(plan)
    correspondence = plan.get('author_correspondence', {})
    r.require(isinstance(correspondence, dict) and all(value == author for value in correspondence.values()),
              'Prepared same-human source correspondence belongs only to this importing human.')
    own, foreign, notices, reservations = [], [], [], []
    reused = set()
    for entry in entries:
        if 'unavailable' in entry:
            r.require(isinstance(entry['unavailable'], str) and entry['unavailable'].strip(),
                      'Describe the actual unavailable dependency at its consumer.')
            notices.append(entry['unavailable'])
            continue
        if 'intake' in entry:
            foreign.append(entry['intake'])
            continue
        path = entry['local']
        if entry.get('reuse'):
            # Reuse may name shared or acquired evidence, but it grants no private-read authority.
            local = r.safe_path(repo.root, path).relative_to(r.paths.resolved_path(repo.root))
            private = r.paths.private_file(local)
            if private:
                r.require(local.parts[1] == author, 'Reuse only the actual importing human\'s own private settings.')
            batch.snapshot.bytes(path)
            reused.add(path)
            own.append((path, private, None if private else material_identity(path)))
            continue
        private, candidate = _destination(repo, path, author)
        # Ownership follows the same resolved object that the source reader uses.
        source_path = r.safe_path(source.root, entry['source']).relative_to(r.paths.resolved_path(source.root))
        source_parts = source_path.parts
        source_private = r.paths.private_file(source_path)
        if source_private or len(source_parts) >= 2 and source_parts[0].casefold() == 'profiles':
            r.require(source_parts[1] == author or correspondence.get(source_parts[1]) == author,
                      'Select only the actual importing human\'s own profile settings.')
        # Ownership does not make private source bytes suitable for public placement.
        if source_private:
            r.require(private, 'Import private profile settings only into the importing human\'s private secrets home.')
        original = source.bytes(entry['source'])
        source_ident = None
        if not source_private:
            source_ident = material_identity(entry['source'])
            _source_author(entry['source'], original, author, correspondence, source_ident,
                           receiving_path=path, receiving=candidate)
            if source_ident and source_ident.kind == 'J' and not _authored_entrance(entry['source'], source_ident):
                entrance = 'mathematics/computations/programs/' + source_ident.name + '/readme.md'
                _source_author(entrance, source.bytes(entrance), author, correspondence, source_ident)
        if 'prepared' in entry:
            raw = links.edit_text(original.decode('utf-8-sig'), entry['prepared'], context='personal import').encode('utf8')
        else:
            raw = original
        before = batch.snapshot.watch(path)
        if before is not None and before != raw:
            fixed = candidate and candidate.kind in 'CTRL'
            r.require(not fixed, 'Preserve the occupied fixed version; reuse it or prepare the appropriate next physical version.')
            r.require(entry.get('expected') == before.decode('utf-8-sig'),
                      'A rolling/profile/document replacement needs its exact expected receiving text.')
        if candidate:
            ident = candidate
            relatives = batch.snapshot.family(ident)
            established = bool(relatives)
            if _authored_entrance(path, ident):
                doc = documents.parse(path, raw.decode('utf-8-sig'))
                if ident.kind == 'T':
                    if source_ident and source_ident.kind == 'T':
                        original_type = _source_task_type(entry['source'], original)
                        for relative in source.family(source_ident):
                            sibling = source.bytes(relative)
                            _source_author(relative, sibling, author, correspondence, material_identity(relative))
                            r.require(_source_task_type(relative, sibling) == original_type,
                                      'Source Task family type is invariant across its actual versions.')
                        r.require(doc.task_type == original_type,
                                  'Task family type is invariant across prepared import; preserve its explicit joint declaration.')
                    from ..execution import records
                    if 'execution' in entry:
                        r.require(doc.task_type == 'ordinary', 'A joint Task has no E.')
                        execution = records.address(path)
                        boundary = _boundary(execution, entry['source'], source,
                                             batch.snapshot.watch(execution), entry['execution'])
                        if boundary is not None:
                            batch.add({execution: boundary})
                if ident.kind == 'U':
                    units = Preparation(repo.root, [ident])
                    batch.snapshots.append(units)
            reservations.append((ident, established))
        batch.add({path: raw})
        own.append((path, private, candidate))

    def validate(read, view):
        from ..execution import records
        entrances = None
        units = []
        for path, private, ident in own:
            reuse = path in reused
            if reuse and path in batch.pending:
                r.require(batch.pending[path] == batch.snapshot.bytes(path),
                          'A reused file must retain its selected local bytes: ' + path)
            if private:
                continue
            raw = read(path)
            if ident and ident.kind == 'J' and not _authored_entrance(path, ident):
                entrance = 'mathematics/computations/programs/' + ident.name + '/readme.md'
                owner = documents.parse(entrance, read(entrance))
                r.require(owner.identity == ident, 'A native J input needs its actual same-group authored entrance.')
            if ident and _authored_entrance(path, ident):
                doc = documents.parse(path, raw)
                if ident.kind in 'STU' and entrances is None:
                    entrances = set(discovery.candidates(repo.root)) | set(batch.pending)
                source_info = None
                if reuse and ident.source_repository:
                    from ..intake.acquire import material_info
                    original = material_info(repo, doc, read=read)
                    source_info = lambda _document: original
                if reuse and ident.kind in 'RL':
                    # The reuse entry names a file. A consumer selecting a
                    # finding supplies the scope for reading its bound inputs.
                    from . import review
                    review.bindings(doc)
                else:
                    inputs = (doc.current,) if doc.current is not None else ()
                    documents.check(doc, read, paths=entrances or (), source_info=source_info,
                                    writing=not reuse and batch.snapshot.watch(path) is None,
                                    decision_inputs=inputs)
                if ident.kind == 'U':
                    units.extend(candidate for candidate in entrances if discovery.unit_namespace(candidate, ident))
        if units:
            discovery.unit_positions(sorted(set(units)), lambda name: read(name) if name in batch.pending
                                     else batch.snapshot.header(name))
        for boundary in (path for path in batch.pending if path.startswith('execution/')):
            record = records.parse(boundary, read(boundary))
            task = records.task_path(record, boundary)
            records.validate_task(repo, record, boundary, documents.parse(task, read(task)))

    batch.add({}, reservations=reservations, validate=validate)
    # Import does not use intake for any own-content branch. Only explicitly
    # reached foreign nodes invoke it, with their own provenance and operation.
    operations = []
    if foreign:
        from ..intake.acquire import acquire
        for options in foreign:
            options = dict(options)
            foreign_root = options.pop('source_root')
            selections = options.pop('selections')
            result = acquire(repo, foreign_root, selections, batch=batch, **options)
            operations.append(result['operation'])
    installed = batch.commit(timeout=timeout)
    return {'materials': [path for path, _, _ in own], 'installed': installed,
            'foreign_operations': operations, 'notices': notices}
