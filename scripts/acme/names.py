"""Canonical local addresses and number registries."""

from pathlib import PurePosixPath
import re

from .storage import ordinary, read_json, require


HOMES = dict(C='claims', T='tasks', S='strategies', R='audits/reviews',
             L='ledger', D='drafts', J='computations/programs', U='audits/literature')
KEY = r'[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*'
SOURCE_KEY = r'[A-Za-z][A-Za-z0-9+_-]*'
AUTHOR = r'author[1-9][0-9]*'
REPO = r'repo[1-9][0-9]*'
FAMILY = re.compile(rf'({KEY})(?:_({REPO}))?_([CTSRLDJ])_([A-Z])(\d{{4,}})(?:_v([1-9]\d*))?', re.ASCII)
UNIT = re.compile(rf'({KEY})(?:_({REPO}))?_U(\d{{3,}})', re.ASCII)


def home(kind, source=None):
    base = PurePosixPath('mathematics', HOMES[kind])
    return base / source if source else base


def native_j_file(path):
    path = PurePosixPath(path)
    programs = home('J')
    return programs in path.parents and (path.parent.parent != programs or path.name != 'readme.md')


def address(path):
    """Return kind, author, origin, family, serial and physical version."""
    path = PurePosixPath(path)
    if path.name == 'readme.md' and path.parent.parent == home('J'):
        name, folder = path.parent.name, path.parent.parent
    else:
        require(path.suffix == '.md', f'Expected material Markdown: {path}')
        name, folder = path.stem, path.parent
    unit = UNIT.fullmatch(name)
    if unit and folder.parent == home('U') and re.fullmatch(SOURCE_KEY, folder.name):
        author, origin, serial = unit.groups()
        require(int(serial) > 0 and serial == f'{int(serial):03d}', f'Noncanonical unit number: {path}')
        require(not re.fullmatch(AUTHOR, author, re.I), f'U needs its readable human author: {path}')
        return 'U', author, origin, name, int(serial), 0
    match = FAMILY.fullmatch(name)
    require(match is not None, f'Noncanonical material name: {path}')
    author, origin, kind, _, serial, version = match.groups()
    require(folder == home(kind) and (kind != 'J' or path.name == 'readme.md'),
            f'Material is outside its canonical home: {path}')
    require(int(serial) > 0 and serial == f'{int(serial):04d}', f'Noncanonical family number: {path}')
    require((kind not in 'CTRL' or version) and (kind not in 'SDJ' or version is None),
            f'Invalid physical version: {path}')
    external = re.fullmatch(AUTHOR, author)
    require((origin and external and kind in 'CTRLJ') or (not origin and not re.fullmatch(AUTHOR, author, re.I)),
            f'Invalid local or acquired author prefix: {path}')
    return kind, author, origin, name.rsplit('_v', 1)[0], int(serial), int(version or 0)


def registry(root, name, field='people'):
    path = ordinary(root, f'repository/{name}.json')
    rows = read_json(path).get(field)
    require(isinstance(rows, list) and all(isinstance(row, dict) and isinstance(row.get('id'), str)
                                          for row in rows), f'Invalid registry: {path.name}')
    require(len({row['id'].casefold() for row in rows}) == len(rows), f'Repeated registry identity: {path.name}')
    return {row['id']: row for row in rows}


def registered(root, author, origin, kind):
    require(re.fullmatch(KEY, author), f'Invalid author key: {author}')
    if origin is None:
        require(not re.fullmatch(AUTHOR, author, re.I) and author in registry(root, 'people'),
                f'Unregistered local author: {author}')
        return
    require(re.fullmatch(REPO, origin) and origin in registry(root, 'repositories', 'repositories'),
            f'Unregistered source repository: {origin}')
    if kind == 'U':
        require(not re.fullmatch(AUTHOR, author, re.I), 'U needs its readable human author.')
        return
    require(kind in 'CTRLJ' and re.fullmatch(AUTHOR, author) and author in registry(root, 'intake-people'),
            f'Unregistered acquired author: {author}')
