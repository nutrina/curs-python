#!/usr/bin/env python3
"""Check exported files and feedback coverage before publishing them."""
from pathlib import Path
import re
from urllib.parse import parse_qs, urlparse
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
EXPORTS = ROOT / 'exports'
SECTIONS = ('Ținta orei', 'Concepte și pași', 'Exemplu ghidat', 'Exerciții', 'Verificare proprie', 'Pentru curioși (opțional)')
FEEDBACK = re.compile(r'^\[💬 Lasă feedback\]\((.+)\)$', re.M)
CHAPTER = re.compile(r'^# Lecția (\d{2}) — ', re.M)


def main():
    paths = sorted(ROOT.glob('lectii/*/README.md'))
    assert len(paths) == 34
    for n, path in enumerate(paths, 1):
        text = path.read_text(encoding='utf-8')
        assert CHAPTER.findall(text) == [f'{n:02}']
        assert re.findall(r'^## (.+)$', text, re.M) == list(SECTIONS)
        feedback = FEEDBACK.findall(text)
        assert len(feedback) == len(SECTIONS)
        for link, heading in zip(feedback, SECTIONS):
            target = urlparse(link)
            query = parse_qs(target.query)
            assert (target.scheme, target.netloc, target.path) == ('https', 'github.com', '/nutrina/curs-python/issues/new')
            assert query['title'] == [f'Lecția {n:02}: {heading}']
            assert f'**Secțiunea:** {heading}' in query['body'][0] and path.relative_to(ROOT).as_posix() in query['body'][0]
        py = list(path.parent.glob('exemple/*.py'))
        blocks = re.findall(r'^```python\n(.*?)^```$', text, re.S|re.M)
        assert len(py) == 1 and blocks == [py[0].read_text(encoding='utf-8')]
        compile(blocks[0], str(py[0]), 'exec')

    merged = (EXPORTS / 'Curs_Python_IX.md').read_text(encoding='utf-8')
    assert CHAPTER.findall(merged) == [f'{n:02}' for n in range(1, 35)]
    guides = sum(len(FEEDBACK.findall(p.read_text(encoding='utf-8'))) for p in ROOT.glob('ghid/*/README.md'))
    assert len(FEEDBACK.findall(merged)) == 34 * len(SECTIONS) + guides
    with ZipFile(EXPORTS / 'Curs_Python_IX.docx') as docx:
        assert docx.testzip() is None
        root = ET.fromstring(docx.read('word/document.xml'))
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        heads = [''.join(t.text or '' for t in p.findall('.//w:t', ns)) for p in root.findall('.//w:p', ns)
                 if p.find('./w:pPr/w:pStyle', ns) is not None and p.find('./w:pPr/w:pStyle', ns).get(f'{{{ns["w"]}}}val') == 'Heading1']
        assert [x.split()[1] for x in heads if x.startswith('Lecția ')] == [f'{n:02}' for n in range(1, 35)]
    pdf = PdfReader(EXPORTS / 'Curs_Python_IX.pdf')
    assert 'Cuprins' in '\n'.join(p.extract_text() for p in pdf.pages[:4])
    alltext = '\n'.join(p.extract_text() for p in pdf.pages)
    assert 'Lecția 34' in alltext and 'De ce Python' in alltext and 'Resurse suplimentare' in alltext
    links = [a.get_object() for page in pdf.pages[:4] for a in page.get('/Annots', [])]
    assert sum('/Dest' in a for a in links) >= 34
    print(f'34 capitole în toate formatele; {34 * len(SECTIONS)} linkuri feedback în lecții; PDF {len(pdf.pages)} pagini și cel puțin 34 destinații în cuprins.')


if __name__ == '__main__':
    main()
