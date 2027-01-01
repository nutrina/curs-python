#!/usr/bin/env python3
"""Build a static site or printable PDF from the GitHub Markdown source."""
import argparse
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import site_theme

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / '.build'
DIST = ROOT / 'dist'
EXPORTS = ROOT / 'exports'
GITHUB = 'https://github.com/nutrina/curs-python'


def pages():
    config = json.loads((ROOT / 'mkdocs.yml').read_text(encoding='utf-8'))
    def walk(items):
        for item in items:
            title, value = next(iter(item.items()))
            if isinstance(value, list):
                yield from walk(value)
            elif value != 'README.md':
                yield title, ROOT / value
    yield from walk(config['nav'])


SANDBOX = re.compile(r'^```python\n(.*?)^```\n+<!-- sandbox -->\n', re.S | re.M)
SANDBOX_NOTE = ('!!! tip "Rulează în browser (opțional)"\n'
                '    Apasă **Run** ca să încerci rapid codul. Poți schimba codul și rula din nou.\n'
                '    Dacă programul cere date, browserul deschide o fereastră mică.\n'
                '    Exercițiile le faci pe calculatorul tău, ca în lecția 01.\n\n')


def sandboxes(text, *, note=True):
    """Site only: a ```python block followed by `<!-- sandbox -->` becomes a Pyodide editor."""
    return SANDBOX.sub(lambda m: (SANDBOX_NOTE if note else '') + '```pyodide\n' + m[1] + '```\n', text)


def site():
    stage = BUILD / 'docs'
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / 'README.md', stage / 'README.md')
    shutil.copy2(ROOT / 'EXPORT.md', stage / 'EXPORT.md')
    shutil.copytree(ROOT / 'lectii', stage / 'lectii', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'ghid', stage / 'ghid', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'assets', stage / 'assets', dirs_exist_ok=True)
    for page in stage.rglob('*.md'):
        text = page.read_text(encoding='utf-8')
        if '<!-- sandbox -->' in text:
            page.write_text(sandboxes(text, note=page.name != 'README.md' or page.parent != stage), encoding='utf-8')
    site_theme.dress(stage, json.loads((ROOT / 'mkdocs.yml').read_text(encoding='utf-8'))['nav'])
    shutil.rmtree(DIST / 'site', ignore_errors=True)
    zensical = Path(sys.executable).with_name('zensical')
    subprocess.run([str(zensical) if zensical.exists() else 'zensical', 'build', '--clean', '-f', 'mkdocs.yml'], cwd=ROOT, check=True)
    assert (DIST / 'site' / 'index.html').is_file(), 'Missing site homepage'


def intro_text():
    intro = (ROOT / 'README.md').read_text(encoding='utf-8').split('\n## Cuprins', 1)[0]
    intro = re.sub(r'\n## Încearcă acum\n.*?(?=\n## )', '\n', intro, flags=re.S)
    return re.sub(r'<!-- DOWNLOADS:BEGIN -->.*?<!-- DOWNLOADS:END -->\n*', '', intro, flags=re.S).strip()


def lesson_text(lesson, *, keep_feedback=False, online_files=False):
    content = lesson.read_text(encoding='utf-8')
    content = re.sub(r'^.*\[Cuprins\]\(\.\./\.\./README\.md\).*$|^---$|^<!-- sandbox -->\n', '', content, flags=re.M)
    if not keep_feedback:
        content = re.sub(r'^\[💬 Lasă feedback\].*$', '', content, flags=re.M)
    if online_files:
        prefix = GITHUB + '/blob/main/' + lesson.parent.relative_to(ROOT).as_posix() + '/'
        content = re.sub(r'\]\((exemple/[^)]+)\)', lambda m: '](' + prefix + m[1] + ')', content)
    else:
        content = re.sub(r'\[`([^`]+)`\]\(exemple/[^)]+\)', r'`\1`', content)
    return content.strip()


def combined(*, keep_feedback=True):
    chapters = '\n\n'.join(lesson_text(lesson, keep_feedback=keep_feedback, online_files=True) for _, lesson in pages())
    intro = intro_text().split('\n', 1)[1].strip()
    return f'{intro}\n\n{chapters}\n'


def downloads(browser):
    import pypandoc
    DIST.mkdir(parents=True, exist_ok=True)
    EXPORTS.mkdir(parents=True, exist_ok=True)
    md = DIST / 'Curs_Python_IX.md'
    md.write_text(combined(), encoding='utf-8')
    docx = DIST / 'Curs_Python_IX.docx'
    pypandoc.convert_text(combined(keep_feedback=False), to='docx', format='gfm', outputfile=str(docx),
                          extra_args=['--metadata=title:Informatică în Python — clasa a IX-a', '--toc', '--toc-depth=2'])
    pdf(browser)
    for suffix in ('md', 'docx', 'pdf'):
        name = f'Curs_Python_IX.{suffix}'
        shutil.copy2(DIST / name, EXPORTS / name)
    print(EXPORTS)


def printable():
    from markdown import markdown
    BUILD.mkdir(parents=True, exist_ok=True)
    path = BUILD / 'curs-pentru-tipar.html'
    intro = intro_text()
    sections, toc = [], []
    for i, (title, lesson) in enumerate(pages(), 1):
        content = lesson_text(lesson)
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
    browser = browser or next((p for p in (shutil.which(x) for x in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome')) if p), None)
    if not browser and fallback.is_file():
        browser = str(fallback)
    if not browser:
        raise SystemExit('Install Chrome/Chromium or use --browser /path/to/executable.')
    document = printable()
    DIST.mkdir(exist_ok=True)
    out = DIST / 'Curs_Python_IX.pdf'
    with tempfile.TemporaryDirectory(prefix='curs-print-') as profile:
        draft = Path(profile) / 'draft.pdf'
        args = [browser, '--headless', '--disable-gpu', '--disable-background-networking', '--no-pdf-header-footer', f'--user-data-dir={profile}', f'--print-to-pdf={draft}']
        if os.environ.get('CI'):
            args += ['--no-sandbox', '--disable-dev-shm-usage']  # GitHub-hosted Ubuntu blocks Chrome's user-namespace sandbox
        print('PDF browser:', browser, flush=True)
        subprocess.run(args + [document.as_uri()], check=True, timeout=180, stdout=subprocess.DEVNULL)
        with draft.open('rb') as f:
            if f.read(5) != b'%PDF-':
                raise RuntimeError('Browser did not produce a PDF.')
        shutil.copy2(draft, out)
    print(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('format', choices=['site', 'html-print', 'pdf', 'exports'])
    parser.add_argument('--browser')
    opts = parser.parse_args()
    if opts.format == 'site':
        site()
    elif opts.format == 'html-print':
        print(printable())
    elif opts.format == 'exports':
        downloads(opts.browser)
    else:
        pdf(opts.browser)


if __name__ == '__main__':
    main()
