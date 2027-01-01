"""Site-only dressing: puts each page on the "appliance shelf" (see assets/curs.css).

Runs on the staged copy in .build/docs, so the lessons, PDF, Markdown and Word exports
never see any of this markup.
"""
import html
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RAFT = ROOT / 'assets' / 'raft'

# One appliance and one page colour per unit, in the order of the units in mkdocs.yml.
UNITS = [('terminal', 'mint'), ('calculator', 'coral'), ('blender', 'blue'), ('calendar', 'yellow'),
         ('window', 'lilac'), ('cabinet', 'mint'), ('notebook', 'coral'), ('toolbox', 'blue'),
         ('printer', 'yellow'), ('scale', 'lilac'), ('flask', 'mint')]
GUIDE = ('cactus', 'yellow')

FENCE = re.compile(r'^(```|~~~)')
TAIL = re.compile(r'\n---\n+(?=\[[^\n]*\n*\Z)')
TOC_LINE = re.compile(r'^- \[(\d\d)\. (.+?)\]\((.+?)README\.md\) — (S\d+)$', re.M)


def units(nav):
    """[(unit title, [lesson README path, ...]), ...] for the nav groups that hold lessons."""
    found = []
    for item in nav:
        title, value = next(iter(item.items()))
        if isinstance(value, list):
            paths = [next(iter(x.values())) for x in value]
            if all(p.startswith('lectii/') for p in paths):
                found.append((title, paths))
    assert len(found) == len(UNITS), f'{len(found)} unități în mkdocs.yml, {len(UNITS)} aparate în UNITS'
    return found


def sections(text):
    """Split at `## ` headings, ignoring lines inside fenced code. First item is the intro."""
    parts, fence = [[]], None
    for line in text.splitlines(keepends=True):
        mark = FENCE.match(line)
        if mark:
            fence = None if fence == mark[1] else fence or mark[1]
        elif fence is None and line.startswith('## '):
            parts.append([])
        parts[-1].append(line)
    return [''.join(p) for p in parts]


def card(text, attrs=''):
    return f'<section class="card" markdown="1"{attrs}>\n\n{text.strip()}\n\n</section>\n\n'


def ground(colour):
    return f'<div class="ground-{colour}" hidden></div>\n\n'


def lesson(text, appliance, colour):
    """A lesson or guide page: title on the shelf, every section on its own card."""
    body, *tail = TAIL.split(text)
    intro, *rest = sections(body)
    perch = f'<div class="perch" aria-hidden="true"><img src="../../assets/raft/{appliance}.svg" alt=""></div>\n\n'
    return (ground(colour) + intro.strip() + '\n\n' + perch + ''.join(map(card, rest)) + ''.join(tail))


def shelf(contents, nav):
    """The table of contents as a shelf: one appliance per unit, its lessons on the label below."""
    entries = {m[3] + 'README.md': m for m in TOC_LINE.finditer(contents)}
    cells = []
    for (title, paths), (appliance, _) in zip(units(nav), UNITS):
        items = ''.join(
            f'<li><a href="{entries[p][3]}"><span class="no">{entries[p][1]}</span>'
            f'<span>{html.escape(entries[p][2])}</span><span class="week">{entries[p][4]}</span></a></li>' for p in paths)
        cells.append(f'<li class="unit"><img src="assets/raft/{appliance}.svg" alt=""><div class="label">'
                     f'<h3>{html.escape(title)}</h3><ul>{items}</ul></div></li>')
    assert sum(len(p) for _, p in units(nav)) == len(entries), 'Cuprinsul din README.md nu se potrivește cu mkdocs.yml'
    cells.append('<li class="unit plant" aria-hidden="true"><img src="assets/raft/cactus.svg" alt=""></li>')
    return '<ul class="shelf">' + ''.join(cells) + '</ul>\n\n'


def home(text, nav):
    intro, *rest = sections(text)
    title, lead = intro.split('\n', 1)
    name, grade = title.removeprefix('# ').split(' — ')
    downloads, lead = lead.split('<!-- DOWNLOADS:END -->')
    subtitle, lead = lead.strip().split('\n', 1)
    first = TOC_LINE.search(text)
    hero = (RAFT / 'hero.svg').read_text(encoding='utf-8').strip()
    out = ['---\nhide:\n  - navigation\n  - toc\n---\n\n', ground('mint'),
           '<div class="hero" markdown="1">\n<div class="hero-text" markdown="1">\n\n',
           f'# {name} <small>{grade}</small>\n\n{subtitle}\n\n',
           f'[Începe cu lecția {first[1]}]({first[3]}README.md){{ .key .key-go }} [Vezi raftul cu lecții](#cuprins){{ .key }}\n\n',
           downloads.strip() + '\n\n<!-- DOWNLOADS:END -->\n\n</div>\n',
           f'<div class="hero-art">{hero}</div>\n</div>\n\n', card(lead)]
    for part in rest:
        if part.startswith('## Cuprins\n'):
            out.append('<section class="cupboard" markdown="1">\n\n## Cuprins\n\n' + shelf(part, nav) + '</section>\n\n')
        else:
            out.append(card(part))
    return ''.join(out)


def dress(stage, nav):
    look = {path: UNITS[i] for i, (_, paths) in enumerate(units(nav)) for path in paths}
    for page in [*stage.glob('lectii/*/README.md'), *stage.glob('ghid/*/README.md')]:
        text = page.read_text(encoding='utf-8')
        page.write_text(lesson(text, *look.get(page.relative_to(stage).as_posix(), GUIDE)), encoding='utf-8')
    readme = stage / 'README.md'
    readme.write_text(home(readme.read_text(encoding='utf-8'), nav), encoding='utf-8')
