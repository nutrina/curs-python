#!/usr/bin/env python3
"""Print the `Lasă feedback` line for one section of a course page.

    python tools/feedback_link.py lectii/01-primul-tau-program-python/README.md "Pentru curioși (opțional)"
    python tools/feedback_link.py ghid/de-ce-python/README.md "De ce Python"

The issue title/body format matches the links already in the lessons.
"""
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import quote, urlencode

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/nutrina/curs-python'


def anchor(heading):
    # GitHub-style anchor: lowercase, drop punctuation, spaces -> hyphens (diacritics kept)
    h = heading.strip().lower()
    h = ''.join(c for c in h if c.isalnum() or c in ' -_' or unicodedata.category(c).startswith('M'))
    return h.replace(' ', '-')


def link(path, section):
    path = Path(path).resolve()
    rel = path.relative_to(ROOT).as_posix()
    first = path.read_text(encoding='utf-8').splitlines()[0]
    m = re.match(r'# Lecția (\d{2}) — (.*)', first)
    if m:
        no, title = m.groups()
        page, issue_title = f'{no} — {title}', f'Lecția {no}: {section}'
    else:
        title = first.lstrip('# ').strip()
        page, issue_title = title, f'{title}: {section}'
    src = f'{BASE}/blob/main/{rel}#{quote(anchor(section))}'
    body = (f'**Lecția:** {page}\n**Secțiunea:** {section}\n**Sursa:** {src}\n\n**Observație:**\n\n'
            '**Dacă un exemplu nu funcționează, ce ai încercat și ce rezultat ai obținut?**\n\n'
            '<!-- Nu include date personale. -->')
    return f'[💬 Lasă feedback]({BASE}/issues/new?{urlencode({"title": issue_title, "body": body}, quote_via=quote)})'


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(link(sys.argv[1], sys.argv[2]))
