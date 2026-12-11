#!/usr/bin/env python3
"""Reserve one number without writing a research material."""

import json
import re
import sys

from acme.markdown import visible
from acme.names import SOURCE_KEY, home, registered
from acme.storage import command, locked, ordinary, read_json, require, write_json


def allocate(root, args):
    with locked(root, args.wait):
        config_path = ordinary(root, 'repository/config.json')
        config = read_json(config_path)
        floor = args.floor or 1
        if args.sponsor:
            path = ordinary(root, 'repository/sponsors.md')
            text = path.read_text(encoding='utf-8-sig') if path.is_file() else ''
            occupied = max((int(n) for n in re.findall(r'\bsponsor([1-9][0-9]*)\b', '\n'.join(visible(text)))),
                           default=0)
            stored = config.get('sponsor_next', 1)
            namespace = 'sponsor_next'
            require(type(stored) is int and stored > 0, 'Invalid sponsor_next.')
            number = max(stored, floor, occupied + 1)
            config[namespace] = number + 1
            identifier, relative = f'sponsor{number}', 'repository/sponsors.md'
        else:
            kind, author, origin = args.kind, args.author, args.source_repository
            registered(root, author, origin, kind)
            prefix = author + ('_' + origin if origin else '')
            target = home(kind, args.source_key)
            unit = kind == 'U'
            namespace = f'U/{args.source_key}/{prefix}' if unit else f'{prefix}_{kind}_{args.line}'
            stub = prefix + '_U' if unit else namespace
            width = 3 if unit else 4
            suffix = '' if kind == 'J' else r'\.md'
            versions = r'_v[1-9][0-9]*' if kind in 'CTRL' else ''
            pattern = re.compile(re.escape(stub) + rf'([0-9]{{{width},}})' + versions + suffix, re.I)
            versioned_j = re.compile(pattern.pattern + r'_v[0-9]+', re.I) if kind == 'J' else None
            directory = ordinary(root, target)
            occupied = 0
            for item in directory.iterdir() if directory.exists() else ():
                if versioned_j and versioned_j.fullmatch(item.name):
                    raise ValueError(f'J main directories use unversioned names: {item.name}')
                if match := pattern.fullmatch(item.name):
                    occupied = max(occupied, int(match[1]))
            counters = config.get('material_next')
            require(isinstance(counters, dict), 'Expected material_next in repository/config.json.')
            require(namespace in counters or not occupied or args.floor is not None,
                    'Initialize the existing namespace with an agent-confirmed --floor.')
            stored = counters.get(namespace, 1)
            require(type(stored) is int and stored > 0, f'Invalid material_next for {namespace}.')
            number = max(stored, floor, occupied + 1)
            counters[namespace] = number + 1
            identifier = f'{stub}{number:0{width}d}'
            filename = identifier + ('_v1' if kind in 'CTRL' else '')
            relative = (target / (filename + ('/readme.md' if kind == 'J' else '.md'))).as_posix()
        write_json(config_path, config)
    return dict(namespace=namespace, id=identifier, number=number, path=relative, next=number + 1)


def main():
    parser = command(__doc__)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument('--kind', choices=list('CTSRLJU'))
    operation.add_argument('--sponsor', action='store_true')
    parser.add_argument('--author')
    parser.add_argument('--source-repository')
    parser.add_argument('--line')
    parser.add_argument('--source-key')
    parser.add_argument('--floor', type=int)
    parser.add_argument('--wait', type=float, default=30)
    args = parser.parse_args()
    if args.floor is not None and args.floor < 1:
        parser.error('--floor must be positive')
    if args.sponsor:
        if any(value is not None for value in (args.author, args.line, args.source_key, args.source_repository)):
            parser.error('--sponsor takes no author, line or source')
    elif not args.author or (args.kind == 'U' and (not re.fullmatch(SOURCE_KEY, args.source_key or '') or args.line)) \
            or (args.kind != 'U' and (not re.fullmatch('[A-Z]', args.line or '') or args.source_key)):
        parser.error('use --author and --line LETTER, or --kind U with --author and --source-key KEY')
    try:
        print(json.dumps(allocate(args.root.resolve(), args), separators=(',', ':')))
    except (OSError, ValueError, TypeError) as error:
        print(error, file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
