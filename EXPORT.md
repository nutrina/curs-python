# Compilare și export

Pe GitHub nu trebuie să instalezi nimic: deschizi [cuprinsul](README.md) și alegi o lecție. Fiecare folder conține un `README.md` și fișierele exemplului în `exemple/`. Pentru lecțiile care citesc date, descarcă și fișierul `.txt` lângă program și rulează din acel folder.

## Site static (HTML)

De la rădăcina copiei locale, cu Python 3.8+:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/build.py site
```

În PowerShell, folosește `py -3 -m venv .venv` și activează mediul cu `\.venv\Scripts\Activate.ps1` sau rulează `.venv\Scripts\python.exe` în loc de `python`. Rezultatul este în `dist/site/`. Compilarea nu publică automat site-ul.

## Descărcări automate

Workflow-ul **Actualizează descărcările cursului** rulează când se schimbă sursa pe `main` și poate fi lansat și manual din **Actions**. Actualizează cele trei fișiere din `exports/` după ce verifică blocurile protejate și build-ul. Descărcările sunt legate în partea de sus a [cuprinsului](README.md). Dacă browserul afișează fișierul `.md` ca text în loc să îl descarce, folosește **Salvează linkul ca…**. Editează lecțiile din `lectii/`, nu fișierele generate.

Reproducere locală: `python tools/protected.py --base origin/main`, `python tools/build.py exports`, apoi `python tools/verify_exports.py`. Ai nevoie de Chrome/Chromium pentru PDF; pachetul de cerințe include Pandoc pentru Word pe runnerul GitHub. Dacă binarul inclus nu rulează pe calculatorul tău (de exemplu, pe unele Mac-uri cu Apple Silicon), instalează Pandoc nativ și setează `PYPANDOC_PANDOC` la calea executabilului. Markdown-ul integral păstrează butoanele de feedback. PDF-ul și Word-ul sunt versiuni pentru citire, fără butoane de feedback.

## PDF sau HTML de tipar

În același mediu:

```bash
python tools/build.py pdf
```

Ai nevoie de Chrome sau Chromium instalat. Dacă nu e detectat automat, folosește `--browser` cu calea către executabil. Rezultatul este `dist/Curs_Python_IX.pdf`, cu un cuprins navigabil. PDF-ul nu include butoanele de feedback. Pentru tipărire manuală, `python tools/build.py html-print` generează un fișier HTML pe care îl poți deschide și tipări din browser.
