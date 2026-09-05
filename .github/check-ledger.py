#!/usr/bin/env python3
"""Check the pinned PC ledger and trailers on newly carried source commits."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def git(*args, cwd=ROOT, input=None):
    return subprocess.check_output(['git', *args], cwd=cwd, input=input, text=True).strip()


def entries(text):
    pairs = re.findall(r'^## (PC-\d{4}): (.*?)(?=^## PC-\d{4}:|\Z)', text, re.M | re.S)
    records = dict(pairs)
    if len(records) != len(pairs):
        raise ValueError('duplicate ledger identifier')
    for number in range(1, 28):
        if f'PC-{number:04d}' not in records:
            raise ValueError('ledger omits an inherited identifier')
    for identifier, record in records.items():
        if 'TODO' in record or '???' in record:
            raise ValueError(f'{identifier}: incomplete ledger entry')
        for field in ('What', 'Why', 'Exit plan', 'Verification'):
            if not re.search(rf'\*\*{field}\*\*:[ \t]*\S', record):
                raise ValueError(f'{identifier}: missing {field}')
        if not re.search(r'Owner: [^*\n]+', record) or 'Category:' not in record:
            raise ValueError(f'{identifier}: missing owner/category')
    return records


def check_message(message, records):
    trailers = git('interpret-trailers', '--parse', input=message)
    identifiers = re.findall(r'^Postgres-Change: (PC-\d{4})$', trailers, re.M)
    if not identifiers:
        raise ValueError('commit lacks a Postgres-Change: PC-NNNN trailer')
    for identifier in identifiers:
        if identifier not in records or 'Category: reference' in records[identifier]:
            raise ValueError(f'{identifier}: must reference a carried-change ledger entry')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger_checkout', type=Path)
    args = parser.parse_args()
    pin = json.loads((ROOT / '.github/postgres-ledger.json').read_text())
    if pin.get('schema_version') != 1:
        raise ValueError('unsupported ledger pin schema')
    for field in ('ledger_commit', 'inherited_baseline', 'upstream_commit'):
        if not re.fullmatch(r'[0-9a-f]{40}', pin[field]):
            raise ValueError(f'invalid immutable source pin: {field}')
    if not re.fullmatch(r'REL_17_\d+', pin['upstream_tag']):
        raise ValueError('upstream tag must identify a PG17 minor release')
    if git('rev-parse', 'HEAD', cwd=args.ledger_checkout) != pin['ledger_commit']:
        raise ValueError('ledger checkout differs from pinned docs commit')
    ledger = (args.ledger_checkout / 'docs/postgres-changes.md').read_bytes()
    if hashlib.sha256(ledger).hexdigest() != pin['ledger_sha256']:
        raise ValueError('ledger checksum mismatch')
    records = entries(ledger.decode())
    # Verify exclusions against the official repository, not an arbitrary local
    # tag. Preserve upstream commits rather than adding our trailers to them.
    git('fetch', '--no-tags', 'https://github.com/postgres/postgres.git',
        f"refs/tags/{pin['upstream_tag']}:refs/supabricks/upstream-audit")
    if git('rev-parse', 'refs/supabricks/upstream-audit^{commit}') != pin['upstream_commit']:
        raise ValueError('official upstream tag differs from pinned commit')
    for field in ('inherited_baseline', 'upstream_commit'):
        git('merge-base', '--is-ancestor', pin[field], 'HEAD')
    commits = git('rev-list', '--no-merges', 'HEAD',
                  '^' + pin['inherited_baseline'], '^' + pin['upstream_commit']).splitlines()
    for commit in commits:
        try:
            check_message(git('show', '-s', '--format=%B', commit), records)
        except ValueError as error:
            raise ValueError(f'{commit}: {error}') from error
    print(f'Pinned ledger and {len(commits)} new carried commit(s) verified.')


if __name__ == '__main__':
    main()
