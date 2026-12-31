"""Audit saved and refreshed Android snapshots offline. Requires Python 3.10+."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'evidence'


def read_tree(text):
    header = re.findall(r'^seq=(\d+)\b', text, re.M)
    refs = [int(n) for n in re.findall(r'^\[e(\d+)\]', text, re.M)]
    if len(header) != 1 or not refs or refs != list(range(len(refs))):
        raise ValueError('Expected one unfiltered snapshot with consecutive element references')
    return int(header[0]), len(refs)


def audit(saved, error):
    """Check the snapshot named by a missing-reference diagnostic against both trees."""
    previous = read_tree(saved)
    refreshed = read_tree(error)
    match = re.search(r'was not found on snapshot seq (\d+) \((?:snapshot lists |element count: )(\d+)(?: elements|, current seq: (\d+))\)', error)
    if not match:
        raise ValueError('Expected a phone-cli missing-reference diagnostic')
    seq, count, current = match.groups()
    reported = int(seq), int(count)
    valid = reported == previous and (current is None or int(current) == refreshed[0])
    return dict(saved=previous, refreshed=refreshed, reported=reported, consistent=valid)


def replay(path):
    return audit((path / 'saved.txt').read_text(), (path / 'error.txt').read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folders', nargs='*', type=Path, help='Directories with saved.txt and error.txt')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--strict', action='store_true', help='Exit 1 for a mismatched diagnostic')
    args = parser.parse_args()
    cases = args.folders or [ROOT / f'{arm}{i}' for arm in ('stock', 'patched') for i in (1, 2)]
    try:
        rows = [dict(case=p.name, **replay(p)) for p in cases]
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        print('Each pair is (snapshot sequence, element count).')
        for r in rows:
            print(f"{r['case']:10} saved {r['saved']}   refreshed {r['refreshed']}   reported {r['reported']}   " +
                  ('OK' if r['consistent'] else 'MISMATCH'))
    return int(args.strict and any(not r['consistent'] for r in rows))


if __name__ == '__main__':
    raise SystemExit(main())
