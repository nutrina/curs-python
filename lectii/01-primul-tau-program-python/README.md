# Lecția 01 — Primul tău program Python

**Săptămâna din planificare:** S1

[Cuprins](../../README.md) · [Lecția 02 →](../02-citire-decizii-si-reprezentari/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pornești de la zero: salvezi și rulezi un fișier, apoi modifici o valoare și verifici ce se schimbă. Repartizează 50 de minute astfel: 15 pentru configurare, 10 pentru concepte, 10 pentru exemplu, 13 pentru exerciții și 2 pentru verificare.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un algoritm este un șir de pași preciși pentru rezolvarea unei probleme.
    - Dacă ai 3 caiete și mai primești 2, poți descrie soluția astfel: pleci de la 3, adaugi 2, comunici suma.
    - În elaborarea unui program, întâi stabilești ce intră și ce trebuie să iasă (analiză), apoi alegi pașii (proiectare), îi scrii într-un limbaj (implementare), verifici rezultatul (testare) și repari cauza abaterilor (depanare).

- În acest curs folosești Python 3.7 sau mai nou (primele exemple folosesc `isascii()`).
    - Dacă nu ai permisiunea să instalezi, folosește un calculator de laborator unde Python este disponibil.
    - Păstrează indentarea și ghilimelele drepte când copiezi codul; în TextEdit poți dezactiva ghilimelele inteligente din Edit → Substitutions.

1. Creează folderul `informatica_9` în `Documents`. Deschide un editor de text simplu.
    - **Windows:** Notepad.
    - **macOS:** TextEdit → **Format → Make Plain Text** (Transformă în text simplu).
    - **Linux:** orice editor de text simplu.
2. Copiază numai codul din chenar, fără titlu sau comenzi.
    - Salvează-l în folder ca 01_caiete.py, cu codare UTF-8.
    - În Notepad alege „All files / Toate fișierele” la tipul fișierului; în TextEdit refuză adăugarea extensiei .txt dacă ți se propune.
    - Verifică numele întreg, nu 01_caiete.py.txt (în Windows poți activa View → Show → File name extensions).
3. Deschide PowerShell în Windows sau Terminal în macOS/Linux.
    - Scrie cd urmat de un spațiu, apoi calea completă a folderului între ghilimele; apasă Enter.
    - Exemple de formă: `cd "C:\Users\Ana\Documents\informatica_9"` sau `cd "/Users/ana/Documents/informatica_9"`.
    - Folosește calea ta: o poți copia din bara de adresă în Explorer sau trage folderul din Finder peste comanda cd urmată de spațiu.
    - În Linux poți folosi și opțiunea „Open in Terminal” din folder.
    - Verifică prin dir în PowerShell sau ls în macOS/Linux: trebuie să vezi 01_caiete.py. cd înseamnă schimbarea folderului curent.
4. Pe macOS/Linux încearcă `python3 --version`; pe Windows încearcă `py -3 --version`.
    - Aștepți un răspuns de forma Python 3.x.y.
    - Dacă lipsește comanda, folosește un Python 3 aprobat de școală sau instalează-l de pe python.org; redeschide terminalul și repetă verificarea.
    - În Windows, dacă py lipsește, dar python --version confirmă Python 3, folosește python în loc de py -3 în tot cursul.
    - Dacă vezi >>>, ai intrat în modul interactiv: scrie exit() și apasă Enter înainte de a da comenzi de terminal.
5. Tastează comanda potrivită din exemplu și apasă Enter.
    - După o modificare, salvează din nou înainte de rulare.
    - În exemplele următoare lucrezi în același folder, cu numele indicat la fiecare oră.

- În cod, o variabilă este un nume pentru o valoare.
    - Semnul = atribuie: se calculează partea dreaptă, apoi rezultatul primește numele din stânga. + adună aici două numere întregi.
    - Ghilimelele drepte delimitează un text, iar print(...) afișează pe un rând valorile dintre paranteze, separate prin spațiu dacă sunt date cu virgulă.
    - Instrucțiunile se execută de sus în jos.
    - Numele de variabile nu au spații și disting litere mari de litere mici.

- Dacă vezi „can't open file”, verifică folderul și extensia cu dir sau ls.
    - Dacă vezi SyntaxError, caută pe linia indicată și pe cea anterioară ghilimele sau paranteze lipsă.
    - Dacă vezi NameError, compară numele afișat cu numele definit.
    - Într-un mesaj lung, citește mai întâi ultimul rând și apoi linia din fișier.
    - Nu introduce comanda de rulare în fișierul .py.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Analiză: intrările sunt două valori deja scrise în program. Proiectare: mai întâi numești cantitățile, apoi calculezi totalul, apoi îl afișezi. După a treia linie, total are valoarea 5, iar initiale și primite au rămas neschimbate.

Salvează codul ca [`01_caiete.py`](exemple/01_caiete.py) (vezi cap. 1).

```python
initiale = 3
primite = 2
total = initiale + primite
print("Total:", total)
```

macOS/Linux: `python3 01_caiete.py`. Windows: `py -3 01_caiete.py` (sau `python 01_caiete.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Total: 5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește. Dacă inițial ai 8 caiete și primești 4, notează valorile celor trei variabile după linia 3; verifică apoi rulând. Control suplimentar: dacă a doua valoare devine 0, totalul trebuie să rămână 8. Indiciu: atribuirea totalului nu rescrie intrările.
2. Depanează. Într-o copie, schimbă doar total din print în Total. Identifică și repară eroarea. Test: la 3 și 2 trebuie să reapară „Total: 5”. Indiciu: numele variabilelor sunt sensibile la majuscule.
3. Construiește un fișier separat pentru totalul paginilor citite dimineața și seara. Teste: 12 și 8 → „Pagini: 20”; 0 și 7 → „Pagini: 7”. Indiciu: pornește de la trei nume cu roluri clare; în versiunea aceasta nu citi de la tastatură.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți indica separat fișierul, comanda și rezultatul? Dacă nu, revino la pașii 2–5. Un rezultat corect la un singur exemplu nu dovedește că orice program este corect.

---

[Cuprins](../../README.md) · [Lecția 02 →](../02-citire-decizii-si-reprezentari/README.md)
