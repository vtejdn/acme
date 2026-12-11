"""Repository-local file access, short locks and atomic replacement."""

import argparse
from contextlib import contextmanager
import errno
import json
import os
from pathlib import Path
import stat
import tempfile
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def command(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    return parser


def ordinary(root, relative):
    relative = Path(relative)
    require(not relative.anchor and all(p not in ('..', '') and p == p.rstrip(' .') and ':' not in p
                                        for p in relative.parts), f'Unsafe path: {relative}')
    path = root
    for part in relative.parts:
        path /= part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode)
                and not (getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT),
                f'Linked repository path: {relative}')
    return path


def read_json(path):
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    require(isinstance(value, dict), f'Expected a JSON object in {path.name}.')
    return value


def replace(path, data):
    handle, temporary = tempfile.mkstemp(prefix='.write-', dir=path.parent)
    try:
        with os.fdopen(handle, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def write_json(path, value):
    replace(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))


@contextmanager
def locked(root, wait=30):
    require(0 <= wait < float('inf'), 'Use a finite nonnegative wait.')
    with ordinary(root, 'repository/.lock').open('a+b') as stream:
        deadline = time.monotonic() + wait
        while True:
            try:
                if os.name == 'nt':
                    import msvcrt
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError as error:
                busy = {errno.EACCES, errno.EAGAIN, errno.EDEADLK, errno.EWOULDBLOCK}
                if error.errno not in busy and getattr(error, 'winerror', None) not in (32, 33):
                    raise
                remaining = deadline - time.monotonic()
                require(remaining > 0, 'Timed out waiting for repository/.lock.')
                time.sleep(min(0.05, remaining))
        yield
