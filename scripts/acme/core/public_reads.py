"""Purpose-specific public access without restricting the underlying raw readers."""
from collections.abc import Set
import json
from pathlib import Path

from . import paths, source_refs


def check(path):
    """Check a relative key; address decoding remains with the address parser."""
    if not source_refs.external(path):
        source_refs.check_path(path)
    paths.check_public_target(path)
    return path


class Reader:
    """Normalize and classify selected paths before callbacks or cached results."""
    def __init__(self, read, *, normalize=None):
        self._read, self._normalize = read, normalize

    @classmethod
    def for_repository(cls, repo, read=None):
        """Reuse the selected repository's resolved root without address-time probes."""
        from . import repository as r
        def relative(path):
            if source_refs.external(path):
                return path
            selected = Path(path)
            if selected.is_absolute():
                selected = selected.relative_to(repo.root)
            return r.relative(repo, selected)
        return cls(read if read is not None else lambda path: r.read_from(repo, path), normalize=relative)

    def check(self, path):
        return check(self._normalize(path) if self._normalize is not None else path)

    def select(self, names):
        """Qualify all explicit owners before discovery or target inspection."""
        return tuple(self.check(path) for path in names)

    def __call__(self, path):
        return self._read(self.check(path))


class Names(Set):
    """Prune enumerated private names and guard explicit availability queries."""
    def __init__(self, names):
        self._names = names

    def __contains__(self, path):
        return check(path) in self._names

    def __iter__(self):
        for path in self._names:
            try:
                check(path)
            except ValueError:
                continue
            yield path

    def __len__(self):
        return sum(1 for _ in self)

    @classmethod
    def _from_iterable(cls, names):
        return frozenset(names)


class View:
    """Public facade over a selected tree; its raw snapshot keeps its own uses."""
    def __init__(self, tree):
        self._tree = tree

    @property
    def root(self):
        return self._tree.root

    @property
    def ref(self):
        return getattr(self._tree, 'ref', None)

    def close(self):
        self._tree.close()

    @property
    def names(self):
        return Names(self._tree.names)

    def bytes(self, path):
        return Reader(self._tree.bytes)(path)

    def header(self, path):
        return Reader(self._tree.header)(path)

    def json(self, path):
        check(path)
        if hasattr(self._tree, 'json'):
            return self._tree.json(path)
        return json.loads(self.bytes(path))

    def existing(self, candidates):
        for path in candidates:
            check(path)
            yield from self._tree.existing((path,))

    def research_view(self):
        from .git_views import research_view
        return research_view(self)
