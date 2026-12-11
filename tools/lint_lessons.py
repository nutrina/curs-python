#!/usr/bin/env python3
"""Mechanical checks for learner-facing lessons (readability, structure, copy-safety).

Rules come from teacher feedback (issues #2, #3, #5). Errors fail the build;
warnings are printed for the author to review. Usage:
    python tools/lint_lessons.py [lectii/NN-slug/README.md ...]
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ['Ținta orei', 'Concepte și pași', 'Exemplu ghidat', 'Exerciții',
            'Verificare proprie', 'Pentru curioși (opțional)']
MAX_SENTENCE = 25      # words
MAX_BULLET = 30        # words in one list item
MAX_PARAGRAPH = 60     # words in one prose paragraph / exercise block
LOOKALIKES = {'\u2212': 'minus Unicode (−)', '\u201c': 'ghilimele “', '\u201d': 'ghilimele ”',
              '\u2018': 'apostrof ‘', '\u2019': 'apostrof ’', '\u00a0': 'spațiu neseparabil'}
CALL_OUTSIDE_CODE = re.compile(r'(?<![`\w.])([A-Za-z_][\w.]*\([^()\s]*\))(?![`\w])')


def words(text):
    text = re.sub(r'`[^`]*`', 'X', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return re.findall(r"[\wăâîșțĂÂÎȘȚ'-]+", text)


def sentences(text):
    text = re.sub(r'`[^`]*`', 'X', text)
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-ZĂÂÎȘȚ„])', text) if s.strip()]


def lint(path):
    errors, warnings = [], []
    text = path.read_text(encoding='utf-8')
    body = re.sub(r'^(```|~~~).*?^\1\s*$', '', text, flags=re.S | re.M)  # prose only
    code = re.findall(r'^```[a-z]*\n(.*?)^```', text, flags=re.S | re.M)
    inline = re.findall(r'`([^`\n]+)`', body)

    heads = re.findall(r'^## (.+)$', text, re.M)
    if heads != SECTIONS:
        errors.append(f'secțiuni {heads} ≠ {SECTIONS}')
    if len(re.findall(r'^\[💬 Lasă feedback\]\(', text, re.M)) != len(heads):
        errors.append('fiecare secțiune trebuie să aibă exact un link „Lasă feedback”')

    for snippet in code + inline:
        for ch, name in LOOKALIKES.items():
            if ch in snippet:
                errors.append(f'{name} în cod: {snippet.strip()[:60]!r}')
    for m in re.finditer(r'(?<![\w`])[\u2212]\d', body):
        errors.append(f'minus Unicode lângă un număr în text (copiat în Python dă SyntaxError): {body[max(0,m.start()-20):m.end()+10]!r}')

    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith(('#', '[💬', '|', '<!--', '**Săptămâna', '[Cuprins', '[←')):
            continue
        indent = len(line) - len(line.lstrip(' '))
        if re.match(r'^(\d+\.|[-*])\s', s):
            if indent >= 8:
                errors.append(f'listă pe 3+ niveluri: {s[:70]!r}')
            if len(words(s)) > MAX_BULLET:
                warnings.append(f'punct de listă cu {len(words(s))} cuvinte (> {MAX_BULLET}): {s[:70]!r}')
        elif len(words(s)) > MAX_PARAGRAPH:
            errors.append(f'paragraf de {len(words(s))} cuvinte (> {MAX_PARAGRAPH}); împarte-l în pași: {s[:70]!r}')
        for sent in sentences(s):
            if len(words(sent)) > MAX_SENTENCE:
                warnings.append(f'propoziție de {len(words(sent))} cuvinte (> {MAX_SENTENCE}): {sent[:70]!r}')
        for m in CALL_OUTSIDE_CODE.finditer(re.sub(r'`[^`]*`|\[[^\]]*\]\([^)]*\)', '', s)):
            warnings.append(f'apel de funcție fără format cod: {m[1]!r}')

    intro = re.search(r'^## Ținta orei\n(.*?)^## ', text, re.S | re.M)
    if intro and re.search(r'\b\d+\s+(de\s+)?minute\b', intro[1]) and 'Repartizează' in intro[1]:
        warnings.append('„Ținta orei” amestecă orarul cu scopul; spune ce înveți și de ce')
    curious = re.search(r'^## Pentru curioși \(opțional\)\n(.*)', text, re.S | re.M)
    if curious and not re.search(r'\]\(https?://', curious[1]):
        errors.append('„Pentru curioși (opțional)” trebuie să aibă cel puțin un link extern')
    return errors, warnings


def main(argv):
    paths = [Path(p) for p in argv] or sorted(ROOT.glob('lectii/*/README.md'))
    total_e = total_w = 0
    for path in paths:
        errors, warnings = lint(path)
        total_e += len(errors); total_w += len(warnings)
        rel = path.resolve().relative_to(ROOT) if path.resolve().is_relative_to(ROOT) else path
        for e in errors:
            print(f'EROARE  {rel}: {e}')
        for w in warnings:
            print(f'atenție {rel}: {w}')
    print(f'{len(paths)} lecții verificate: {total_e} erori, {total_w} atenționări.')
    return 1 if total_e else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
