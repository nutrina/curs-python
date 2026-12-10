#!/usr/bin/env python3
"""Validate manual Markdown blocks against the published Git revision."""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BEGIN = re.compile(rb'<!-- USER-LOCK:BEGIN ([a-z0-9][a-z0-9-]*) -->')
END = re.compile(rb'<!-- USER-LOCK:END ([a-z0-9][a-z0-9-]*) -->')
FENCE = re.compile(rb'^ {0,3}(`{3,}|~{3,})(.*)$')


def blocks(data):
    found = {}
    current = None
    fence = None
    for n, line in enumerate(data.splitlines(keepends=True), 1):
        value = line.rstrip(b'\r\n')
        match = FENCE.match(value)
        if match:
            mark, tail = match.groups()
            if fence is None:
                fence = mark
            elif mark[:1] == fence[:1] and len(mark) >= len(fence) and not tail.strip():
                fence = None
            if current:
                current[1].append(line)
            continue
        start = BEGIN.fullmatch(value) if fence is None else None
        stop = END.fullmatch(value) if fence is None else None
        if fence is None and value.lstrip().startswith(b'<!-- USER-LOCK:') and not (start or stop):
            raise ValueError(f'line {n}: malformed USER-LOCK marker')
        if start:
            if current or start[1] in found:
                raise ValueError(f'line {n}: nested or duplicate USER-LOCK')
            current = (start[1], [line])
        elif stop:
            if not current or current[0] != stop[1]:
                raise ValueError(f'line {n}: unmatched USER-LOCK end')
            found[current[0]] = b''.join(current[1] + [line])
            current = None
        elif current:
            current[1].append(line)
    if current:
        raise ValueError('unclosed USER-LOCK')
    return found


def compare(old, new):
    before, after = blocks(old), blocks(new)
    for key, value in before.items():
        if after.get(key) != value:
            raise ValueError(f'protected block changed or was removed: {key.decode()}')
    if [k for k in after if k in before] != list(before):
        raise ValueError('protected blocks were reordered')
    return len(before)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', default='origin/main')
    a = p.parse_args()
    known = {name.decode('utf-8') for name in git('ls-tree', '-r', '-z', '--name-only', a.base).split(b'\x00') if name.endswith(b'.md') and not name.startswith(b'exports/')}
    paths = known | {p.relative_to(ROOT).as_posix() for p in (ROOT / 'lectii').glob('*/README.md')} | {'README.md', 'EXPORT.md'}
    count = 0
    for name in sorted(paths):
        old = git('show', f'{a.base}:{name}') if name in known else b''
        path = ROOT / name
        try:
            count += compare(old, path.read_bytes() if path.is_file() else b'')
        except ValueError as exc:
            p.exit(1, f'{name}: {exc}\n')
    print(f'{len(paths)} Markdown sources checked; {count} protected blocks unchanged.')


if __name__ == '__main__':
    main()
