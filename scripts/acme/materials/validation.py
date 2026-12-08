"""Shared necessary material locator checks, independent of storage schemas."""
import os
from pathlib import PurePosixPath

from . import identity
from ..core import repository as r
from ..core import paths as public_paths
from ..core import public_reads


def read_material(repo, path, material_data=None):
    def selected(name):
        if material_data is not None and name in material_data:
            return material_data[name]
        if hasattr(repo, 'selected_tree'):
            return repo.selected_tree.bytes(name)
        return r.read_bytes(r.safe_path(repo.root, name), root=repo.root)
    return public_reads.Reader.for_repository(repo, selected)(path)


def visible_markdown(text):
    """Visible content from the shared bounded declaration regions."""
    from ..core import links as research_links
    return research_links.visible_markdown(text)


def validate_locator_targets(locators, read, paths=()):
    """Check explicit locators through a text/bytes reader, without a store schema."""
    from ..core import links as research_links
    read = public_reads.Reader(read)
    data = {}
    for path in read.select(paths):
        data[path] = read(path)
    anchors = {}
    for item in locators:
        path = read.check(item['path'])
        if path not in data:
            data[path] = read(path)
        if item.get('anchor') and path.lower().endswith('.md'):
            if path not in anchors:
                text = data[path].decode('utf-8-sig') if isinstance(data[path], bytes) else data[path]
                anchors[path] = research_links.anchor_occurrences(text)
            r.require(anchors[path][item['anchor']] == 1,
                      'Received required anchor missing: ' + path + '#' + item['anchor']
                      if not anchors[path][item['anchor']] else 'Received required anchor ambiguous: ' + path + '#' + item['anchor'])


def validate_locators(repo, locators, paths=(), material_data=None):
    """Check declared local files/anchors, without judging bytes or mathematics."""
    validate_locator_targets(locators, lambda path: read_material(repo, path, material_data), paths)


def check_fixed_input_location(path):
    local = path
    if os.name == 'nt':
        # Windows can open the same local directory with trailing dots or spaces.
        local = '/'.join(part.rstrip(' .') for part in PurePosixPath(path).parts)
    r.require(not public_paths.in_computation_outputs(local),
              'A fixed input or review target needs a retained location outside computation outputs: ' + path)


def native_computation_target(path):
    """Identify a declared J child from its address without reading the payload."""
    public_paths.check_local_role(path)
    public_paths.check_public_target(path)
    try:
        ident = identity.parse(path)
    except ValueError:
        return False
    if ident.kind != 'J':
        return False
    entrance = 'mathematics/computations/programs/' + ident.name + '/readme.md'
    parts = PurePosixPath(path).parts
    r.require(len(parts) >= 5 and parts[3] == ident.name
              and parts[:3] in {('mathematics', 'computations', 'programs'),
                               ('mathematics', 'computations', 'outputs')},
              'A declared computation target needs its actual J storage identity.')
    return path != entrance


def _navigation_path(root, owner, path, planned):
    public_paths.check_local_role(path)
    # Only this explicitly selected private file's internal navigation retains
    # its owning context. Other private targets stay barred before any access.
    if path != owner or not public_paths.private_file(owner):
        public_paths.check_public_target(path)
    if public_paths.in_pdf_store(path):
        # Generic logical source navigation never resolves the mount.
        return None
    root = public_paths.resolved_path(root)
    located = public_paths.ordinary_path(root, path)
    public_paths.check_required_directories(root, located.relative_to(root), planned=planned,
                                           context='Required navigation directory')
    # Only actual selected file paths supply these structural parent facts.
    # A component boundary keeps an unrelated similarly named sibling out.
    pending_parent = any(name.startswith(path + '/') for name in planned)
    if pending_parent:
        public_paths.check_required_directories(root, located.relative_to(root), planned=planned,
                                               include_target=True, context='Required navigation directory')
        return located, True
    if path in planned:
        return located, False
    if not located.exists():
        raise FileNotFoundError('Referenced local target is missing: ' + path)
    return located, located.is_dir()


def validate_navigation_targets(root, owner, locators, read, *, planned=()):
    """Check explicitly supplied navigation locators and return their guard."""
    from ..core import links
    locators, directory_anchors = tuple(locators), set()
    for item in locators:
        path, anchor = item['path'], item.get('anchor', '')
        target = _navigation_path(root, owner, path, planned)
        if target is None:
            continue
        _located, directory = target
        if directory:
            if anchor and path.lower().endswith('.md'):
                directory_anchors.add(path)
            continue
        if anchor and path.lower().endswith('.md'):
            raw = read(path)
            text = raw.decode('utf-8-sig') if isinstance(raw, bytes) else raw
            r.require(links.anchor_occurrences(text)[anchor] == 1,
                      'Referenced Markdown anchor is missing or ambiguous: ' + path + '#' + anchor)

    def recheck():
        for item in locators:
            path = item['path']
            target = _navigation_path(root, owner, path, planned)
            if path in directory_anchors and path not in planned:
                r.require(target is not None and target[1], 'Selected navigation target changed from a directory: ' + path)
    return recheck
