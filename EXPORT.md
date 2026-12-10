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

## PDF sau HTML de tipar

În același mediu:

```bash
python tools/build.py pdf
```

Ai nevoie de Chrome sau Chromium instalat. Dacă nu e detectat automat, folosește `--browser` cu calea către executabil. Rezultatul este `dist/Curs_Python_IX.pdf`, cu un cuprins navigabil. PDF-ul nu include butoanele de feedback. Pentru tipărire manuală, `python tools/build.py html-print` generează un fișier HTML pe care îl poți deschide și tipări din browser.
