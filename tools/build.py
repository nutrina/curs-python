#!/usr/bin/env python3
"""Build a static site or printable PDF from the GitHub Markdown source."""
import argparse
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / '.build'
DIST = ROOT / 'dist'


def pages():
    config = json.loads((ROOT / 'mkdocs.yml').read_text(encoding='utf-8'))
    for item in config['nav'][1:]:
        title, path = next(iter(item.items()))
        yield title, ROOT / path


def site():
    stage = BUILD / 'docs'
    stage.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / 'README.md', stage / 'README.md')
    shutil.copy2(ROOT / 'EXPORT.md', stage / 'EXPORT.md')
    shutil.copytree(ROOT / 'lectii', stage / 'lectii', dirs_exist_ok=True)
    subprocess.run([sys.executable, '-m', 'mkdocs', 'build', '--strict'], cwd=ROOT, check=True)
    assert (DIST / 'site' / 'index.html').is_file(), 'Missing site homepage'


def printable():
    from markdown import markdown
    BUILD.mkdir(parents=True, exist_ok=True)
    path = BUILD / 'curs-pentru-tipar.html'
    intro = (ROOT / 'README.md').read_text(encoding='utf-8').split('\n## Cuprins', 1)[0]
    sections, toc = [], []
    for i, (title, lesson) in enumerate(pages(), 1):
        content = lesson.read_text(encoding='utf-8')
        content = re.sub(r'^\[💬 Lasă feedback\].*$|^.*\[Cuprins\]\(\.\./\.\./README\.md\).*$|^---$', '', content, flags=re.M)
        content = re.sub(r'\[`([^`]+)`\]\(exemple/[^)]+\)', r'`\1`', content)
        toc.append(f'<li><a href="#lectia-{i}">{html.escape(title)}</a></li>')
        sections.append(f'<article id="lectia-{i}">{markdown(content, extensions=["fenced_code", "tables"])}</article>')
    path.write_text('''<!doctype html><html lang="ro"><head><meta charset="utf-8">
<title>Informatică în Python — clasa a IX-a</title><style>
@page {size:A4; margin:18mm} body {font:11pt/1.45 system-ui,sans-serif;color:#142031}
article {break-before:page} h1,h2,h3 {break-after:avoid;line-height:1.15;color:#153a64}
a {color:#184d81} pre {white-space:pre-wrap;overflow-wrap:anywhere;background:#f3f5f8;padding:.5em}
code {font-family:monospace;font-size:.95em} table {border-collapse:collapse}
th,td {padding:.25em .5em;border:1px solid #c0c8d2} li {margin-bottom:.2em}
</style></head><body>''' + markdown(intro) + '<h2>Cuprins</h2><ul>' + ''.join(toc) + '</ul>' + ''.join(sections) + '</body></html>', encoding='utf-8')
    return path


def pdf(browser):
    fallback = Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    browser = browser or next((p for p in (shutil.which(x) for x in ('chromium', 'chromium-browser', 'google-chrome', 'chrome')) if p), None)
    if not browser and fallback.is_file():
        browser = str(fallback)
    if not browser:
        raise SystemExit('Install Chrome/Chromium or use --browser /path/to/executable.')
    document = printable()
    DIST.mkdir(exist_ok=True)
    out = DIST / 'Curs_Python_IX.pdf'
    with tempfile.TemporaryDirectory(prefix='curs-print-') as profile:
        draft = Path(profile) / 'draft.pdf'
        subprocess.run([browser, '--headless', '--disable-gpu', '--disable-background-networking', '--no-pdf-header-footer', f'--user-data-dir={profile}', f'--print-to-pdf={draft}', document.as_uri()], check=True, timeout=100, stdout=subprocess.DEVNULL)
        with draft.open('rb') as f:
            if f.read(5) != b'%PDF-':
                raise RuntimeError('Browser did not produce a PDF.')
        shutil.copy2(draft, out)
    print(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('format', choices=['site', 'html-print', 'pdf'])
    parser.add_argument('--browser')
    opts = parser.parse_args()
    if opts.format == 'site':
        site()
    elif opts.format == 'html-print':
        print(printable())
    else:
        pdf(opts.browser)


if __name__ == '__main__':
    main()
