#!/usr/bin/env python3
"""Optionally check the public ACME release metadata."""

from datetime import date, datetime, timezone
from http.client import HTTPException
import json
import re
import sys
import time
from urllib.request import HTTPRedirectHandler, build_opener

from acme.storage import command, locked, ordinary, read_json, require, write_json


OFFICIAL = 'https://github.com/vtejdn/acme'
URL = 'https://raw.githubusercontent.com/vtejdn/acme/main/framework/version.json'
CACHE = 'repository/framework-update-check.json'
LIMIT = 256 * 1024
FIELDS = ('last_attempt_on', 'result', 'latest_version', 'notified_version')


def version(value):
    require(isinstance(value, str) and re.fullmatch(r'(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}', value),
            f'Invalid release version: {value!r}')
    return tuple(map(int, value.split('.')))


def metadata(value):
    require(isinstance(value, dict) and value.keys() == {'framework_version'}, 'Invalid framework metadata.')
    version(value['framework_version'])
    return value['framework_version']


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch():
    deadline = time.monotonic() + 10
    with build_opener(NoRedirect()).open(URL, timeout=10) as response:
        require(response.geturl() == URL, 'Unexpected metadata URL.')
        data = bytearray()
        read = getattr(response, 'read1', response.read)
        while chunk := read(min(65536, LIMIT + 1 - len(data))):
            data.extend(chunk)
            require(len(data) <= LIMIT and time.monotonic() <= deadline, 'Metadata response exceeded its limit.')
        require(time.monotonic() <= deadline, 'Metadata response timed out.')
    return metadata(json.loads(data))


def cached(path):
    state = dict.fromkeys(FIELDS)
    if path.exists():
        try:
            data = read_json(path)
            if data.get('notified_version') is not None:
                version(data['notified_version'])
                state['notified_version'] = data['notified_version']
            day = date.fromisoformat(data.get('last_attempt_on') or '').isoformat()
            require(day == data['last_attempt_on'], 'Invalid UTC cache date.')
            latest = data.get('latest_version')
            if data.get('result') == 'success':
                version(latest)
            else:
                require(data.get('result') == 'unavailable' and latest is None, 'Invalid cached result.')
            state.update(last_attempt_on=day, result=data['result'], latest_version=latest)
        except (ValueError, TypeError):
            pass
    return state


def check(root, *, force=False, offline=False, notified=None, download=fetch):
    installed = metadata(read_json(ordinary(root, 'framework/version.json')))
    enabled = read_json(ordinary(root, 'repository/config.json')).get('framework_update_check', True)
    require(type(enabled) is bool, 'framework_update_check must be Boolean.')
    path = ordinary(root, CACHE)
    state = cached(path)
    today = datetime.now(timezone.utc).date().isoformat()
    if notified is not None:
        require(version(notified) > version(installed), 'Record only a reminder for a newer release.')
        with locked(root):
            path = ordinary(root, CACHE)
            state = cached(path)
            state['notified_version'] = notified
            write_json(path, state)
        status = 'notified'
    elif not enabled or offline:
        status = 'disabled' if not enabled else 'offline'
    else:
        if force or state['last_attempt_on'] != today:
            try:
                latest = download()
                version(latest)
                result = 'success'
            except (OSError, HTTPException, ValueError):
                latest, result = None, 'unavailable'
            with locked(root):
                path = ordinary(root, CACHE)
                state = cached(path)
                day = state['last_attempt_on'] or ''
                if force or day < today:
                    state.update(last_attempt_on=today, result=result, latest_version=latest)
                    write_json(path, state)
        status = state['result']
    latest = state['latest_version']
    due = (status == 'success' and version(latest) > version(installed)
           and (not state['notified_version'] or version(latest) > version(state['notified_version'])))
    return dict(installed_version=installed, status=status, reminder_due=due, official_repository=OFFICIAL, **state)


def main():
    parser = command(__doc__)
    parser.add_argument('--force', action='store_true')
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--notified')
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.root.resolve(), force=args.force, offline=args.offline, notified=args.notified)))
    except (OSError, ValueError, TypeError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
