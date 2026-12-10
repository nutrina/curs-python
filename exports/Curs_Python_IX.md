**Științe ale naturii · Curs pentru studiu individual · 2026–2027**

Curs pentru studiu individual · Anul școlar 2026–2027 · 34 de ore a câte 50 de minute.

Nu ai nevoie să fi programat înainte. Începe cu capitolul 01: îți pregătești folderul, editorul și terminalul. Apoi, la fiecare oră, citește conceptele, copiază și rulează exemplul, încearcă exercițiile într-un fișier separat și încheie cu verificarea proprie. Dacă o oră nu îți recomandă alt ritm, împarte timpul astfel: 10 minute pentru concepte, 12 pentru exemplu, 25 pentru exerciții și 3 pentru verificare. Citește indiciul doar când te blochezi; încearcă extensiile opționale dacă îți rămâne timp.

Capitolele păstrează săptămânile din tabelul „Planificare calendaristică”, Informatică, clasa a IX-a, Științe ale naturii, 2026–2027, care indică programa aprobată prin O.M. nr. 3.716/2026. La fiecare capitol găsești unitatea și codurile competențelor asociate ei în planificare. S7 („Școala altfel”) și S29 („Școala verde”) nu au capitole de informatică aici. S35 și S36 rămân ore de consolidare.

# Lecția 01 — Primul tău program Python

**Săptămâna din planificare:** S1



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

Salvează codul ca [`01_caiete.py`](https://github.com/nutrina/curs-python/blob/main/lectii/01-primul-tau-program-python/exemple/01_caiete.py) (vezi cap. 1).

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

# Lecția 02 — Citire, decizii și reprezentări

**Săptămâna din planificare:** S2



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Citești date, alegi o ramură și descrii același algoritm în pseudocod și prin blocuri grafice. Ai nevoie să poți rula un fișier din cap. 1.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- input() ia o linie de la tastatură; după ce o scrii, apeși Enter.
    - Rezultatul este text chiar dacă scrii 3. int(text) convertește un text valid precum "3" la întreg.
    - Pentru exemplul de azi acceptăm doar un caracter ASCII dintre 0 și 9: text.isascii() verifică dacă textul conține numai caractere ASCII, text.isdecimal() dacă e format din cifre zecimale și nu e gol, iar len(text) dă numărul de caractere.
    - Punctul înainte de isascii() sau isdecimal() cere textului să execute o operație proprie (o metodă).
    - Cu and toate condițiile trebuie să fie adevărate. == compară egalitatea (nu atribuie ca =); >= înseamnă „mai mare sau egal”.

- if condiție: începe o decizie.
    - Liniile retrase cu 4 spații alcătuiesc blocul executat dacă e adevărată. else: este aliniat cu if și începe blocul alternativ.
    - O decizie poate sta într-un alt bloc; mai adaugi 4 spații.
    - Nu amesteca taburi cu spații. * înmulțește, - scade, iar / împarte și produce un număr de tip float (cu punct zecimal).
    - Dacă scrii 2.5 în cod, folosești punct, nu virgulă.

- Scrie pseudocodul cu verbe și retrageri: CITEȘTE text; DACĂ textul e o cifră acceptată, transformă în număr și decide la prag; ALTFEL afișează date nevalide.
    - Pseudocodul se verifică ușor pe hârtie, dar nu-l rulezi ca Python.
    - Pe hârtie, desenează o elipsă Start, un paralelogram pentru citire, un romb pentru validare, săgeți Da/Nu, un dreptunghi pentru conversie și încă un romb pentru prag.
    - Ieșirile în paralelograme conduc la o elipsă Stop.
    - Schema arată bine ramurile, dar devine voluminoasă pentru programe mari.

- Python este un limbaj de nivel înalt, mai apropiat de exprimarea umană decât limbajele de nivel scăzut, apropiate de instrucțiunile procesorului.
    - Interpretorul de comenzi (PowerShell sau shell-ul din Terminal) lansează Python, nu execută el codul Python.
    - Un compilator traduce cod dintr-o reprezentare în alta înainte de execuție; de exemplu, Python-ul obișnuit (CPython) traduce intern în bytecode, apoi execută acel bytecode.
    - Același algoritm se poate scrie în mai multe limbaje.

- O comparație produce o valoare logică: `True` înseamnă adevărat și `False` înseamnă fals.
    - Cu `and`, dacă prima condiție este falsă, Python nu o mai evaluează pe a doua; acest detaliu va conta la accesul prin index în cap. 4.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Verifici dacă un borcan are cel puțin 5 semințe. Validarea vine înainte de conversie. La 5, condiția de prag e adevărată; la 4, execuția intră în else-ul interior; la text nevalid nu se execută int deloc.

Salvează codul ca [`02_prag.py`](https://github.com/nutrina/curs-python/blob/main/lectii/02-citire-decizii-si-reprezentari/exemple/02_prag.py) (vezi cap. 1).

```python
text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    seminte = int(text)
    if seminte >= 5:
        print("Destule")
    else:
        print("Mai trebuie")
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 02_prag.py`. Windows: `py -3 02_prag.py` (sau `python 02_prag.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
5
```

Rezultat în terminal:

```text
Destule
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
4
```

Rezultat în terminal:

```text
Mai trebuie
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
x
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește ramurile pe schiță pentru 9, 0 și 55, înainte să rulezi. Control: 55 trebuie respins fără conversie. Indiciu: verifică mai întâi lungimea, nu pragul.
2. Depanează. Într-o copie, retrage linia print("Destule") cu doar 4 spații și rulează. Repară retragerea; testele 4 și 5 trebuie să dea rezultatele din exemplu. Indiciu: corpul lui if interior are un nivel în plus.
3. Construiește un verificator pentru cel puțin 7 răsaduri. Teste: 6 → „Mai trebuie”; 7 → „Destule”; linie goală → „Intrare nevalida”. Indiciu: separă verificarea formatului de verificarea cantității.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica de ce 55 este respins deși 55 ≥ 5? Dacă ai dificultăți, urmărește cele două romburi ale schemei în ordinea lor.

# Lecția 03 — Repetiții, module și costul unui algoritm

**Săptămâna din planificare:** S3



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești o repetiție, propui teste și compari timpul și memoria folosite de două strategii. Reia citirea și retragerea din cap. 2.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- for zi in range(1, n + 1): repetă blocul pentru zi = 1, 2, …, n. range pornește de la primul argument și nu include al doilea.
    - Dacă n = 0, nu există iterații. total = total + zi e o actualizare: întâi citești totalul vechi, apoi salvezi suma ca total nou.
    - Ca să depanezi, fă un tabel pe hârtie cu câte un rând per iterație: zi, total înainte, total după.

- Pentru proiectarea modulară împarte responsabilitățile: alege formatul intrării și validează-l; calculează; prezintă rezultatul.
    - Azi separi operațiile prin blocuri de cod; în cap. 9 le vei pune și în funcții.
    - Pentru testare separă formatul datelor (de exemplu x sau linie goală) de comportament (0, 1, cazul obișnuit și limita superioară acceptată).
    - Un test are intrare, rezultat așteptat și rezultat observat.

- Dacă generalizezi calculul la n zile, bucla adună de n ori: timpul crește liniar, O(n), iar numărul de valori suplimentare stocate rămâne constant, O(1).
    - Două bucle până la n, una în cealaltă, pot avea n × n pași, O(n²); dacă sunt doar una după alta, ai 2n pași, O(n).
    - În această estimare numeri operații elementare ignorând constantele și termenii de ordin mai mic: 3n² + 2n are ordin O(n²).
    - O formulă fără buclă precum n × (n + 1) / 2 cere O(1) operații aritmetice în acest model; nu considerăm aici costul aritmeticii pe numere enorme.
    - Dacă păstrezi câte o valoare pentru fiecare zi, spațiul suplimentar poate crește la O(n).

- Consola primește și afișează linii.
    - O interfață grafică oferă ferestre, etichete, butoane și casete text; un fișier păstrează datele între rulări.
    - Calculele pot rămâne aceleași indiferent de interfață.
    - Vei construi ferestre în cap. 14–15 și vei folosi fișiere în cap. 16–17.

- Funcția `range` cu două argumente începe la primul și se oprește înainte de al doilea.
    - De pildă, `range(1, 4)` oferă 1, 2 și 3.
    - Verifică traseul în tabel înainte să modifici bucla.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În ziua 1 citești o pagină, în ziua 2 două, și așa mai departe. Introduci numărul de zile (o cifră). Pentru 4, totalul evoluează 0 → 1 → 3 → 6 → 10. Linia cu print nu este retrasă în interiorul buclei: de aceea apare un singur total.

Salvează codul ca [`03_lectura.py`](https://github.com/nutrina/curs-python/blob/main/lectii/03-repetitii-module-si-costul-unui-algoritm/exemple/03_lectura.py) (vezi cap. 1).

```python
text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    n = int(text)
    total = 0
    for zi in range(1, n + 1):
        total = total + zi
    print("Pagini:", total)
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 03_lectura.py`. Windows: `py -3 03_lectura.py` (sau `python 03_lectura.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
4
```

Rezultat în terminal:

```text
Pagini: 10
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Pagini: 0
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
x
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește în tabel cazul 3; subliniază câte adunări se fac. Control: pentru 1 apare „Pagini: 1”. Indiciu: la fiecare rând copiezi totalul după pas în coloana „înainte” a rândului următor.
2. Depanează oprirea prea devreme: schimbă temporar n + 1 în n. Găsește primul test dintre 0 și 1 care dezvăluie defectul și repară-l. Indiciu: ultima valoare din range este cu 1 sub limita sa superioară.
3. Construiește un program pentru totalul pașilor dacă în ziua i mergi 100 × i pași. Teste: 0 → 0, 3 → 600, 5 → 1500; o literă → intrare nevalidă. Indiciu: păstrează validarea și schimbă doar contribuția unei zile. Opțional: compară numărul de actualizări cu varianta cu formulă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți numi intrarea, calculul și ieșirea ca trei părți distincte și poți spune ce test verifică o limită? Dacă nu, colorează cele trei părți ale codului pe hârtie.

# Lecția 04 — Cifre: extragere, adăugare și parcurgere

**Săptămâna din planificare:** S4



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Extragerea și adăugarea unei cifre devin operații pe întregi, nu trucuri de text. Folosești atribuirea, validarea și retragerea din cap. 1–3.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pentru n ≥ 0 și d > 0, n // d dă câtul întreg, iar n % d dă restul.
    - La 407 împărțit la 10, câtul este 40 și restul este 7.
    - Așadar n % 10 ia cifra din dreapta; n // 10 o îndepărtează.
    - Pentru cifra sutelor, întâi tai ultimele două cifre cu `n // 100`, apoi iei restul la 10: `(n // 100) % 10`.

- Pentru a lipi cifra c la dreapta, înmulțești n cu 10 și aduni c.
    - La stânga, cifra trebuie mutată peste toate cele k poziții ale lui n: c × 10 la puterea k + n.
    - În Python exponentul se scrie **.
    - Pentru n = 0, k = 1; nu păstrăm zerouri de început în întregi.
    - Exemplu: 4 la stânga lui 0 produce 40.

- while condiție: repetă blocul cât timp condiția este adevărată. > înseamnă „strict mai mare”.
    - Testul se face inclusiv înaintea primei iterații.
    - În bucla de extragere, copia se micșorează la fiecare pas (împărțire întreagă la 10), așa că bucla se termină.
    - Pentru 0 tratezi explicit singura cifră.
    - Lucrând pe o copie păstrezi n pentru calculele ulterioare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Tastează un întreg fără semn, cu maximum 6 cifre și fără zerouri la început (cu excepția lui 0), apoi Enter. Literele și spațiile sunt respinse; verificarea text[0] folosește prima poziție (numerotarea începe la 0) și este sigură aici: după and ajungi la ea numai dacă textul are cel puțin două caractere. Adăugăm cifra 8 la dreapta și la stânga. La 407, copia devine 407 → 40 → 4 → 0, iar k crește până la 3. <= înseamnă „mai mic sau egal”.

Salvează codul ca [`04_cifre.py`](https://github.com/nutrina/curs-python/blob/main/lectii/04-cifre-extragere-adaugare-si-parcurgere/exemple/04_cifre.py) (vezi cap. 1).

```python
text = input()
if len(text) <= 6 and text.isascii() and text.isdecimal():
    if len(text) > 1 and text[0] == "0":
        print("Intrare nevalida")
    else:
        n = int(text)
        copie = n
        k = 0
        if copie == 0:
            print("Cifra:", 0)
            k = 1
        while copie > 0:
            print("Cifra:", copie % 10)
            copie = copie // 10
            k = k + 1
        print("Dreapta:", n * 10 + 8)
        print("Stanga:", 8 * 10 ** k + n)
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 04_cifre.py`. Windows: `py -3 04_cifre.py` (sau `python 04_cifre.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
407
```

Rezultat în terminal:

```text
Cifra: 7
Cifra: 0
Cifra: 4
Dreapta: 4078
Stanga: 8407
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Cifra: 0
Dreapta: 8
Stanga: 80
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
007
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Fă un tabel cu copie și k pentru 91; compară apoi cu ecranul. Test suplimentar: la 90 prima cifră afișată trebuie să fie 0. Indiciu: restul este cifra scoasă, nu câtul.
2. Modifică cifra 8 în 2 la ambele adăugări. Teste: 407 → 4072 și 2407; 0 → 2 și 20. Indiciu: nu schimba actualizarea copiei.
3. Construiește un program care numără cifrele egale cu 0. Teste: 1002 → 2, 0 → 1, 19 → 0. Indiciu: incrementarea contorului depinde de rest; păstrează cazul n = 0 separat.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce variabilă se micșorează până la 0? De ce n rămâne disponibil pentru adăugări? Dacă răspunsurile se confundă, urmărește separat n și copie în tabel.

# Lecția 05 — Multipli, divizori și factori primi

**Săptămâna din planificare:** S5



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Găsești multipli și divizori prin rest; descompui un număr în factori primi. Reia range din cap. 3 și //, %, while din cap. 4.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pentru numere pozitive, d divide n dacă n % d == 0.
    - Atunci n este multiplu al lui d; poți și genera multipli înmulțind d cu 1, 2, 3, … .
    - Un test la d = 0 nu este definit.
    - Numerele prime sunt întregi mai mari decât 1 cu exact doi divizori pozitivi: 1 și numărul însuși.
    - 1 nu este prim.

- Pentru a enumera divizorii unui n mic, încerci toți candidații de la 1 până la n.
    - Pentru factori primi, pornești cu 2; împarți cât timp candidatul divide restul de descompus.
    - Abia apoi treci la candidatul următor.
    - Dacă un candidat compus ar divide restul, un factor mai mic al acestuia ar fi trebuit eliminat deja.
    - Poți opri când d × d depășește restul: dacă restul mai mare decât 1 ar fi compus, ar avea un factor până la rădăcina sa.
    - La final, acel rest este un ultim factor prim.
    - Planifică o verificare: produsul factorilor trebuie să refacă n, inclusiv repetițiile.

- Pentru a decide dacă `n > 1` este prim, cauți un divizor de la 2 în sus.
    - Dacă nu găsești niciunul până la `d * d > n`, numărul este prim: pentru orice produs al unor factori mai mari decât 1, unul dintre factori nu depășește rădăcina numărului.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Intrarea acceptată este un număr întreg între 1 și 999, fără semn, introdus ca text de cel mult trei cifre ASCII. Pentru 12, la d = 2 copia trece 12 → 6 → 3, apoi 3 se afișează ca factor rămas. Numărul 1 are divizorul 1 și nu are factori primi.

Salvează codul ca [`05_factori.py`](https://github.com/nutrina/curs-python/blob/main/lectii/05-multipli-divizori-si-factori-primi/exemple/05_factori.py) (vezi cap. 1).

```python
text = input()
if len(text) <= 3 and text.isascii() and text.isdecimal():
    n = int(text)
    if n > 0:
        for d in range(1, n + 1):
            if n % d == 0:
                print("Divizor:", d)
        rest = n
        d = 2
        while d * d <= rest:
            while rest % d == 0:
                print("Factor:", d)
                rest = rest // d
            d = d + 1
        if rest > 1:
            print("Factor:", rest)
    else:
        print("Intrare nevalida")
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 05_factori.py`. Windows: `py -3 05_factori.py` (sau `python 05_factori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
12
```

Rezultat în terminal:

```text
Divizor: 1
Divizor: 2
Divizor: 3
Divizor: 4
Divizor: 6
Divizor: 12
Factor: 2
Factor: 2
Factor: 3
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
1
```

Rezultat în terminal:

```text
Divizor: 1
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
7
```

Rezultat în terminal:

```text
Divizor: 1
Divizor: 7
Factor: 7
```

**Probă 4**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Notează succesiunea valorilor lui rest pentru 18 și verifică prin rulare. Control: produsul factorilor trebuie să fie 18. Indiciu: după ce 2 nu mai divide, păstrează restul curent pentru următorul d.
2. Adaugă un contor de divizori. Teste: 12 → 6, 1 → 1, 7 → 2. Indiciu: numără succesele testului cu %, nu toți candidații.
3. Afișează primii patru multipli pozitivi ai lui n, înaintea divizorilor. Teste: 3 → 3, 6, 9, 12; 1 → 1, 2, 3, 4. Indiciu: lucrează cu patru valori consecutive ale unui multiplicator. Opțional: numără încercările buclei de divizori pentru 12 și 999.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica diferența dintre „3 divide 12” și „3 este factor prim al lui 12”? Încearcă aceeași comparație folosind 4 în loc de 3.

# Lecția 06 — CMMDC cu scăderi și cu resturi

**Săptămâna din planificare:** S6



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Calculezi cel mai mare divizor comun în două moduri și compari numărul actualizărilor. Reia comparațiile și restul din cap. 2 și 4.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- CMMDC pentru două numere pozitive este cel mai mare dintre divizorii lor comuni.
    - Un divizor comun al lui a și b divide și diferența a − b; invers, dacă divide b și a − b, divide și suma lor a.
    - De aceea poți înlocui valoarea mai mare cu diferența fără a schimba mulțimea divizorilor comuni.
    - Când valorile devin egale, acea valoare este CMMDC.
    - Nu folosi această buclă cu o intrare 0: scăderea lui 0 nu face progres.

- A doua metodă folosește a = q × b + r: divizorii comuni ai lui a și b sunt aceiași cu ai lui b și r.
    - Actualizezi perechea la (b, r); r este mai mic decât b.
    - Când b devine 0, valoarea din a este CMMDC.
    - Calculează r înainte să rescrii a. != înseamnă „diferit de”.
    - Folosește câte o pereche de copii, ca a doua metodă să pornească din aceleași date.
    - Compară iterațiile, nu timpi măsurați pe o singură rulare; o iterație nu are exact același cost în cele două variante.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modifică a și b în primele două linii pentru alte încercări (întregi pozitivi mici; nu tastezi date în consolă). Pentru 20 și 12, metoda cu scăderi parcurge (20, 12) → (8, 12) → (8, 4) → (4, 4). Metoda cu resturi parcurge (20, 12) → (12, 8) → (8, 4) → (4, 0).

Salvează codul ca [`06_euclid.py`](https://github.com/nutrina/curs-python/blob/main/lectii/06-cmmdc-cu-scaderi-si-cu-resturi/exemple/06_euclid.py) (vezi cap. 1).

```python
a = 20
b = 12
if a > 0 and b > 0:
    x = a
    y = b
    pasi = 0
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
        pasi = pasi + 1
    print("Scaderi:", x, "pasi:", pasi)
    x = a
    y = b
    pasi = 0
    while y != 0:
        rest = x % y
        x = y
        y = rest
        pasi = pasi + 1
    print("Resturi:", x, "pasi:", pasi)
else:
    print("Alege numere pozitive")
```

macOS/Linux: `python3 06_euclid.py`. Windows: `py -3 06_euclid.py` (sau `python 06_euclid.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Scaderi: 4 pasi: 3
Resturi: 4 pasi: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice perechile pentru 9 și 6 în ambele variante. Test de control: CMMDC trebuie să fie 3 în ambele. Indiciu: în metoda cu resturi pui fostul y în x.
2. Schimbă datele în 24 și 1, compară iterațiile, apoi testează 8 și 8. Pentru 24 și 1 scăderile sunt mai multe, iar cele două rezultate sunt 1. Pentru 8 și 8 ambele rezultate sunt 8. Indiciu: la valori egale, bucla de scăderi nu pornește.
3. Scrie o variantă doar cu resturi care acceptă și o valoare 0, dar refuză perechea (0, 0) printr-un mesaj. Teste: (0, 9) → 9; (9, 0) → 9; (9, 6) → 3; (0, 0) → mesaj. Indiciu: separă situația ambelor valori nule de oprirea buclei la y = 0.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu e suficient să găsești orice divizor comun? Ce arată cazul (24, 1) despre alegerea metodei?

# Lecția 07 — Atelier: probe experimentale în kituri egale

**Săptămâna din planificare:** S8



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi o problemă interdisciplinară cu CMMDC, apoi verifici ce înseamnă rezultatul în context. Reia algoritmul cu resturi din cap. 6.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Ai două tipuri de probe, x și y bucăți.
    - Vrei cât mai multe kituri identice și nu vrei să rămână probe.
    - Dacă alegi k kituri, k trebuie să dividă ambele cantități.
    - Cel mai mare k posibil este CMMDC.
    - După ce găsești k, conținutul unui kit este x // k și y // k.
    - Datele inițiale trebuie păstrate separat de perechea rescrisă de Euclid.
    - Verifici la final prin înmulțire: numărul de kituri × conținutul pe kit trebuie să refacă fiecare cantitate.

- Pentru acest model acceptăm doar cantități pozitive.
    - Când intrarea nu respectă modelul, mesajul explică restricția și nu încerci împărțirea.
    - Reia cap. 2 pentru blocurile de validare.
    - Aceeași idee se aplică la tăierea a două panglici în bucăți de lungime egală: acolo CMMDC reprezintă lungimea maximă, nu numărul maxim de bucăți.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosește 18 probe A și 12 probe B, date fixate în cod. În calcul, (18, 12) → (12, 6) → (6, 0); după buclă contorizezi câte probe de fiecare tip intră în cele 6 kituri. Linia de control refolosește totalurile prin reconstituire.

Salvează codul ca [`07_kituri.py`](https://github.com/nutrina/curs-python/blob/main/lectii/07-atelier-probe-experimentale-in-kituri-egale/exemple/07_kituri.py) (vezi cap. 1).

```python
probe_a = 18
probe_b = 12
if probe_a > 0 and probe_b > 0:
    a = probe_a
    b = probe_b
    while b != 0:
        rest = a % b
        a = b
        b = rest
    kituri = a
    pe_kit_a = probe_a // kituri
    pe_kit_b = probe_b // kituri
    print("Kituri:", kituri)
    print("Pe kit:", pe_kit_a, pe_kit_b)
    print("Control:", kituri * pe_kit_a, kituri * pe_kit_b)
else:
    print("Cantitatile trebuie sa fie pozitive")
```

macOS/Linux: `python3 07_kituri.py`. Windows: `py -3 07_kituri.py` (sau `python 07_kituri.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Kituri: 6
Pe kit: 3 2
Control: 18 12
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Desenează tabelul a, b, rest pentru 14 și 21. Verifică rulând. Control: ieșirea „Control” trebuie să refacă 14 și 21. Indiciu: un rest de 0 oprește bucla la pasul următor.
2. Testează și documentează cazul cantităților egale (12 și 12) și cazul unei cantități 0. Teste: 12 kituri cu câte 1 și 1; iar pentru 0 și 12 se afișează numai mesajul de restricție. Indiciu: modifică doar intrările de la început.
3. Adaptează programul pentru două panglici cu lungimi exprimate în cm. Afișează lungimea maximă și numărul total de bucăți. Teste: (18, 12) → lungime 6, bucăți 5; (7, 5) → lungime 1, bucăți 12. Indiciu: întâi reformulează ce măsoară fiecare rezultat.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți spune de ce cel mai mare divizor contează chiar dacă și k = 1 ar permite construirea kiturilor? Dacă nu, recitește cerința de maximizare.

# Lecția 08 — Evaluare: numere și alegerea testelor

**Săptămâna din planificare:** S9



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Arăți că poți analiza, verifica și transfera algoritmi pe întregi. Recapitulează cap. 3–7. Încearcă exemplul de antrenament, apoi rezervă circa 30 de minute sarcinilor fără a modifica exemplul original.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pe ciornă notează ce date accepți, ce vrei să obții și ce mărime se schimbă în buclă.
    - Pentru o proprietate a cifrelor, separă ultima cifră și scurtează copia (cap. 4).
    - Pentru proprietăți de divizibilitate, întreabă-te exact ce număr este împărțit la ce; verifică mereu că împărțitorul nu este 0 (cap. 5–6).
    - După program, testează un caz obișnuit și o limită.
    - La fiecare sarcină păstrează intrarea și rezultatul observat, chiar dacă diferă de cel așteptat.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: numără divizorii pari ai unui număr pozitiv mic. Valoarea este fixată la începutul fișierului. Pentru 8, candidații 2, 4 și 8 îndeplinesc ambele condiții; la ceilalți contorul rămâne neschimbat. Nu este rezolvarea uneia dintre sarcinile de mai jos.

Salvează codul ca [`08_antrenament.py`](https://github.com/nutrina/curs-python/blob/main/lectii/08-evaluare-numere-si-alegerea-testelor/exemple/08_antrenament.py) (vezi cap. 1).

```python
n = 8
contor = 0
for d in range(1, n + 1):
    if n % d == 0 and d % 2 == 0:
        contor = contor + 1
print("Divizori pari:", contor)
```

macOS/Linux: `python3 08_antrenament.py`. Windows: `py -3 08_antrenament.py` (sau `python 08_antrenament.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Divizori pari: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește algoritmul cifrelor: pentru 5210, notează toate perechile (cifră extrasă, copie după împărțire), apoi repetă cu 90. Control pentru 90: exact două perechi, iar copia finală este 0. Indiciu: fă două coloane, pentru rest și cât.
2. Depanează pe hârtie, apoi în fișierul tău: cineva compară numărul n cu 0 în condiția buclei de cifre, dar schimbă doar copia. Corectează condiția, astfel încât programul să afișeze cifrele de la dreapta la stânga. Nu rula varianta defectă. Teste: 86 → 6, 8; 9 → 9. Indiciu: urmărește care nume chiar se modifică.
3. Construiește un program care spune dacă două numere pozitive sunt prime între ele (CMMDC = 1) și afișează CMMDC. Teste: (14, 25) → Da, 1; (18, 24) → Nu, 6; (1, 1) → Da, 1. Indiciu: lasă clasificarea după bucla de calcul.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai predat un tabel pentru sarcina 1, un fișier pentru fiecare dintre sarcinile 2–3 și teste observate? Marchează unde ai avut nevoie de ajutor; nu schimba datele unui test ca să ascunzi un defect.

# Lecția 09 — Funcții: din pași în subprograme

**Săptămâna din planificare:** S10



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Definești și apelezi o funcție proprie. Deosebești ce intră, ce se întâmplă local și ce se întoarce. Reia variabilele și blocurile din cap. 1–2.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un subprogram grupează instrucțiuni care pot fi refolosite.
    - În Python definim o funcție cu def.
    - În antetul def mililitri(pe_pahar, pahare):, cele două nume dintre paranteze sunt parametri; corpul are 4 spații de retragere.
    - Definirea nu execută corpul.
    - Un apel precum mililitri(250, 3) pornește corpul cu argumentele 250 și 3 legate de parametri în ordinea scrisă.

- total din corp este local: nu există în afara apelului.
    - Numele atribuite în afara funcțiilor sunt globale la nivelul acestui fișier.
    - Funcțiile pot citi nume globale, dar e mai ușor să le testezi când primesc datele prin parametri.
    - Dacă atribui unui nume în corp, el e în mod obișnuit local; nu schimba globale prin funcții în acest curs.
    - Parametrii sunt și ei locali fiecărui apel.

- return transmite valoarea înapoi și încheie apelul.
    - Apelantul decide ce face cu rezultatul. print doar afișează; nu transmite acea valoare apelantului (rezultatul său este None, adică lipsa unei valori utile).
    - O funcție fără return explicit întoarce None.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Programul modelează porții de apă. La primul apel funcția calculează 750; dimineata îl reține. La al doilea apel total este calculat din noii parametri și nu afectează dimineata. La final poți aduna ambele rezultate tocmai pentru că au fost returnate, nu doar afișate.

Salvează codul ca [`09_portii.py`](https://github.com/nutrina/curs-python/blob/main/lectii/09-functii-din-pasi-in-subprograme/exemple/09_portii.py) (vezi cap. 1).

```python
def mililitri(pe_pahar, pahare):
    total = pe_pahar * pahare
    return total

dimineata = mililitri(250, 3)
seara = mililitri(200, 2)
print("Dimineata:", dimineata)
print("Seara:", seara)
print("Total:", dimineata + seara)
```

macOS/Linux: `python3 09_portii.py`. Windows: `py -3 09_portii.py` (sau `python 09_portii.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Dimineata: 750
Seara: 400
Total: 1150
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește apelul mililitri(125, 4) pe hârtie: numește parametrii, totalul local și valoarea returnată. Control: dacă al doilea argument devine 0, rezultatul este 0. Indiciu: potrivește întâi pozițiile argumentelor.
2. Într-o copie, înlocuiește return total cu print(total). Rulează și explică de ce apare None la afișarea dimineata și de ce adunarea eșuează. Repară până obții iar 1150. Indiciu: urmărește ce primește atribuirea din apel.
3. Scrie o funcție care întoarce distanța parcursă la mai multe ture, în metri; folosește rezultatele a două apeluri pentru distanța totală. Teste: (400, 3) → 1200, (200, 4) → 800, iar împreună → 2000. Indiciu: funcția calculează, apelantul afișează.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă redenumești total doar în interiorul funcției (atât atribuirea, cât și return), se schimbă ieșirea? Poți explica fără să invoci variabile globale?

# Lecția 10 — Funcții de bibliotecă: măsurători și conversii

**Săptămâna din planificare:** S11



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Alegi operația potrivită dintre radical, valoare absolută, parte întreagă, rotunjire și conversie. Reia apelul din cap. 9.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Funcțiile int, float, str, abs și round sunt disponibile fără import. float("2.5") convertește textul la un număr cu zecimale, iar str(25) face textul "25".
    - Conversia cere format valid: float("2,5") produce ValueError. int(3.9) taie fracția spre zero; int(-3.9) este -3.
    - Pentru partea întreagă matematică (cel mai mare întreg ≤ x) folosești math.floor: pentru -3.9 dă -4. abs(x) dă distanța față de zero.

- import math îți pune la dispoziție modulul math din biblioteca standard. math.sqrt(x) calculează rădăcina pătrată pentru x ≥ 0 (x < 0 produce ValueError). round(x, 2) rotunjește o valoare la două zecimale, fără să promită afișarea zerourilor finale.
    - Pentru valori exact la mijloc, round alege vecinul par (de exemplu round(2.5) = 2 și round(3.5) = 4); multe fracții zecimale nu se reprezintă exact.
    - Nu folosi round ca înlocuitor pentru floor.

- Text + text lipește textele fără spațiu automat; număr + număr adună.
    - Un text și un număr nu se adună direct.
    - Când vrei un text precum "Proba 7", convertești 7 cu str sau tipărești separat prin virgulă la print.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un punct este deplasat cu −2.5 cm pe orizontală și cu 6 cm pe verticală. Datele sunt deja în cod. Într-un triunghi dreptunghic, distanța este radicalul sumei pătratelor deplasărilor. Funcțiile din exemplu produc rezultate diferite pe aceeași valoare negativă.

Salvează codul ca [`10_masurare.py`](https://github.com/nutrina/curs-python/blob/main/lectii/10-functii-de-biblioteca-masuratori-si-conversii/exemple/10_masurare.py) (vezi cap. 1).

```python
import math

dx = float("-2.5")
dy = 6
lungime = math.sqrt(dx ** 2 + dy ** 2)
eticheta = "Proba " + str(7)
print(eticheta)
print("Abatere:", abs(dx))
print("Spre zero:", int(dx))
print("In jos:", math.floor(dx))
print("Distanta:", round(lungime, 2))
```

macOS/Linux: `python3 10_masurare.py`. Windows: `py -3 10_masurare.py` (sau `python 10_masurare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Proba 7
Abatere: 2.5
Spre zero: -2
In jos: -3
Distanta: 6.5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice abs, int și math.floor pentru -1.2 și +1.2 (în cod scrie 1.2 pentru valoarea pozitivă). Verifică prin rulare; control suplimentar: la -2.0, int și floor trebuie să coincidă. Indiciu: „în jos” nu înseamnă „spre zero”.
2. Modifică datele la dx = 1 și dy = 1. Test: distanța rotunjită la două zecimale e 1.41; la o zecimală e 1.4. Indiciu: rotunjește după calcul, nu înainte.
3. Scrie un program care convertește o temperatură dată ca text valid, calculează abaterea absolută față de 20 °C și afișează abaterea cu round la o zecimală. Teste: "17.25" → 2.8; "20" → 0.0; "21.5" → 1.5. Indiciu: gândește ordinea conversie → diferență → modul → rotunjire.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Explică de ce -2.5 trecut prin int și prin math.floor produce întregi diferiți. Dacă răspunsul nu e clar, desenează axa numerelor lângă −3 și −2.

# Lecția 11 — Colecții și evaluare: subprograme

**Săptămâna din planificare:** S12



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești funcții predefinite pentru statistici simple, apoi lucrezi independent. Reia cap. 9–10; alocă ultimelor trei sarcini aproximativ 25 de minute.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Poți pune mai multe valori în ordine scriindu-le între paranteze pătrate, separate prin virgule: [12, 14, 14] este o listă.
    - Azi o folosești ca argument; o studiezi pe larg în cap. 19–25. [] este lista goală. len(valori) numără pozițiile, inclusiv repetițiile; sum(valori) adună; min și max aleg cea mai mică și cea mai mare valoare.
    - Pentru lista goală, len și sum dau 0, dar min și max nu au ce alege (ValueError).
    - Tot pentru lista goală, media prin împărțire ar avea împărțitorul 0.

- Alege un contract al funcției: ce valori primește, ce rezultat întoarce pentru date normale și ce face la zero valori.
    - Funcția de antrenament întoarce un text atât la date normale, cât și la cele goale.
    - Poți separa afișarea de calcul chiar dacă rezultatul calculat este un text.
    - Când scrii exercițiile, alege și testează cazurile-limită înainte de a declara programul gata.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: un sumar al unor timpi de reacție imaginari. Pentru lista de trei valori, întâi se confirmă că lista nu e goală, apoi se formează textul. La lista goală, return din if încheie imediat apelul. Acest exemplu nu calculează media sau abaterea cerute în evaluare.

Salvează codul ca [`11_sumar.py`](https://github.com/nutrina/curs-python/blob/main/lectii/11-colectii-si-evaluare-subprograme/exemple/11_sumar.py) (vezi cap. 1).

```python
def sumar(valori):
    if len(valori) == 0:
        return "Fara masuratori"
    return "Total: " + str(sum(valori)) + ", n: " + str(len(valori))

masuratori = [12, 14, 14]
print(sumar(masuratori))
print("Extreme:", min(masuratori), max(masuratori))
print(sumar([]))
```

macOS/Linux: `python3 11_sumar.py`. Windows: `py -3 11_sumar.py` (sau `python 11_sumar.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Total: 40, n: 3
Extreme: 12 14
Fara masuratori
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește pe hârtie o funcție care întoarce max(valori) - min(valori): ce fac cele două apeluri pentru [5, 2, 5]? Controlează separat cazul [7], cu rezultat 0. Indiciu: repetițiile contează la len, nu schimbă extremele.
2. Depanează logica unei medii scrise ca sum(valori) / len(valori) fără validare. Pune verificarea în funcție, astfel încât pentru [] să întoarcă textul „Fara masuratori”. Teste: [] → mesaj, [4, 6] → 5.0, [8] → 8.0. Indiciu: ramura pentru cazul gol trebuie să oprească apelul înainte de împărțire.
3. Construiește abatere_cea_mai_mare(valori, tinta): pentru listă nevidă întoarce distanța maximă față de țintă, rotunjită la o zecimală. Pentru listă goală întoarce „Fara masuratori”. Teste: [18.5, 20, 21], țintă 20 → 1.5; [23, 24], țintă 20 → 4; [] → mesaj. Indiciu: compară distanțele celor două extreme față de țintă; include un test în care cea mai îndepărtată valoare e sub țintă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru funcțiile scrise, poți indica antetul, argumentele și rezultatul? Notează ce teste ai observat și de ce min nu e apelat pentru [].

# Lecția 12 — Obiecte: construiești o dată calendaristică

**Săptămâna din planificare:** S13



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Recunoști clasa, obiectul, membrii de date și metodele. Ai folosit deja punctul pe un text în cap. 2 și import în cap. 10.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O clasă descrie un tip de obiect: ce date au asemenea obiecte și ce operații oferă.
    - Un obiect este o instanță concretă.
    - Modulul datetime din biblioteca standard pune la dispoziție clasa date. datetime.date(an, luna, zi) construiește o dată.
    - Poți crea mai multe obiecte din aceeași clasă; fiecare păstrează propriile valori.

- Punctul în zi.month cere un atribut (o valoare, fără paranteze), iar zi.isoformat() cere apelul unei metode (cu paranteze).
    - O dată oferă atribute precum day, month, year și metoda isoformat, care întoarce text în forma AAAA-LL-ZZ.
    - Metoda weekday() are convenția luni = 0, …, duminică = 6.
    - O dată imposibilă, de exemplu 31 aprilie, produce ValueError: testul se face la creare, nu când o afișezi.
    - Atributele unui date nu se rescriu direct; construiești un alt obiect.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi data primei observații a lunii. Ambele obiecte au atributul day, dar valorile sunt diferite. Pentru unele operații ai nevoie de numărul lunii, pentru altele de data completă în text.

Salvează codul ca [`12_calendar.py`](https://github.com/nutrina/curs-python/blob/main/lectii/12-obiecte-construiesti-o-data-calendaristica/exemple/12_calendar.py) (vezi cap. 1).

```python
import datetime

prima = datetime.date(2027, 3, 1)
a_doua = datetime.date(2027, 3, 15)
print("Luna:", prima.month)
print("Prima:", prima.isoformat())
print("A doua:", a_doua.isoformat())
print("Aceeasi luna:", prima.month == a_doua.month)
print("Ziua saptamanii:", prima.weekday())
```

macOS/Linux: `python3 12_calendar.py`. Windows: `py -3 12_calendar.py` (sau `python 12_calendar.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Luna: 3
Prima: 2027-03-01
A doua: 2027-03-15
Aceeasi luna: True
Ziua saptamanii: 0
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice ce atribute coincid pentru datele 1 martie și 1 aprilie din 2027. Control: day al ambelor este 1. Indiciu: o valoare comună nu înseamnă obiecte cu aceleași date.
2. Înlocuiește data a_doua cu 31 aprilie, rulează și citește ultima linie a erorii. Corectează la 30 aprilie. Test: apare 2027-04-30 și comparația lunilor dă False. Indiciu: verificarea are loc la instanțiere.
3. Construiește două obiecte pentru începutul și sfârșitul unei lecturi. Afișează ambele date ISO și dacă sunt în aceeași zi a săptămânii. Teste: 1 și 8 martie 2027 → True; 1 și 2 martie → False. Indiciu: compară rezultatele metodelor, nu datele.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În prima.isoformat(), care este obiectul și care este metoda? Dă și un exemplu de acces fără paranteze.

# Lecția 13 — Obiecte care lucrează împreună

**Săptămâna din planificare:** S14



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești două clase predefinite împreună și înveți cum să alegi o metodă din documentație. Reia clasele date și atributul day din cap. 12.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- datetime.timedelta(days=7) construiește o durată. days=7 este un argument numit: precizezi rolul valorii, nu doar poziția ei.
    - Litera s face parte din numele parametrului.
    - Operatorul + este definit și pentru o dată plus o durată: obții alt obiect date.
    - Diferența dintre două date produce un timedelta; atributul days spune câte zile are.
    - Compară prin == datele calendaristice, nu modul în care le afișezi.

- Când cauți o operație nouă, verifică numele clasei, tipul rezultatului și exemplele pentru metoda dorită.
    - Poți deschide documentația instalată cu python3 -m pydoc datetime sau py -3 -m pydoc datetime; dacă intri într-un vizualizator paginat, apasă q pentru a ieși.
    - Opțiunea -m rulează un modul disponibil fără să creezi un fișier propriu.
    - Caută descrierea lui date și a lui timedelta; nu confunda atributul day cu days.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Planifici două vizite. Prima dată rămâne 26 ianuarie; adunarea trece în luna februarie. Diferența dintre vizite întoarce o durată, nu un obiect date și nici un text. Nu introduci date în consolă.

Salvează codul ca [`13_vizite.py`](https://github.com/nutrina/curs-python/blob/main/lectii/13-obiecte-care-lucreaza-impreuna/exemple/13_vizite.py) (vezi cap. 1).

```python
import datetime

start = datetime.date(2027, 1, 26)
pauza = datetime.timedelta(days=7)
urmatoarea = start + pauza
interval = urmatoarea - start
print("Start:", start.isoformat())
print("Urmatoarea:", urmatoarea.isoformat())
print("Pauza:", interval.days)
```

macOS/Linux: `python3 13_vizite.py`. Windows: `py -3 13_vizite.py` (sau `python 13_vizite.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Start: 2027-01-26
Urmatoarea: 2027-02-02
Pauza: 7
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice data următoare dacă pauza este de 0 zile sau de 1 zi. Control suplimentar: dacă pornești pe 31 ianuarie și adaugi o zi, obții 1 februarie. Indiciu: aduni durata, nu numărul zilei din lună.
2. Într-o copie scrie interval.day în ultima linie. Repară după ce citești AttributeError (obiectul nu oferă atributul cerut). Test: „Pauza: 7”. Indiciu: în pydoc citește întâi descrierea lui timedelta.
3. Afișează data cu 3 zile înainte de o vizită planificată și distanța în zile. Teste: 2027-03-02 → 2027-02-27 și 3; 2028-03-02 → 2028-02-28 și 3. Indiciu: scade durata din dată; 2028 este bisect.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica ce tip de obiect produce „dată minus dată” și ce tip produce „dată minus durată”? Verifică tipurile după semnificație, nu după numele variabilelor.

# Lecția 14 — Tkinter: fereastră, etichetă, buton și casetă

**Săptămâna din planificare:** S15



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o interfață în care un buton determină citirea unei casete și actualizarea unei etichete. Reia apelurile și obiectele din cap. 9 și 12. Ai nevoie de sesiune grafică locală și Python cu Tcl/Tk.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Înainte să copiezi codul, încearcă python3 -m tkinter (Windows: py -3 -m tkinter; adaptează dacă folosești python, cap. 1).
    - Ar trebui să vezi o fereastră de probă; închide-o.
    - Dacă apare ModuleNotFoundError pentru tkinter sau _tkinter, folosește un Python cu suport Tcl/Tk (în Linux poate fi un pachet separat, de exemplu python3-tk pe Debian/Ubuntu pentru Python-ul de sistem; cere ajutor dacă nu poți instala).
    - Un mesaj despre display indică lipsa unei sesiuni grafice utilizabile.
    - Nu folosi un terminal la distanță pentru interacțiune; poți face testul fără fereastră descris mai jos.

- Tk creează fereastra.
    - Label afișează text, Entry primește o singură linie, Button declanșează o acțiune.
    - Primul argument la aceste controale este părintele, adică obiectul în care sunt așezate. pack așază controalele unul după altul; fără o metodă de așezare, controlul nu devine vizibil. mainloop așteaptă evenimente.
    - După lansare lucrezi în fereastră, nu tastezi intrările în terminal; terminalul își recapătă comanda după ce închizi fereastra.

- command=actualizeaza transmite funcția însăși, fără paranteze: Tk o apelează ulterior.
    - Funcția citește caseta prin get și schimbă eticheta prin config(text=...).
    - Ea citește obiectele create la nivelul fișierului, dar nu reasignează acele nume. strip() taie spațiile de la capetele textului. import sys permite citirea argumentelor de terminal din sys.argv; in verifică dacă un element apare într-o colecție.
    - Folosim --test ca să rulezi numai calculul, fără import tkinter și fără fereastră.

- În `import tkinter as tk`, cuvântul `as` dă modulului un nume mai scurt.
    - `tk.Label(...)` înseamnă că iei clasa `Label` din acel modul.
    - Pentru calculul fără fereastră nu ai nevoie de Tcl/Tk.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pornește în mod normal, scrie Mara în casetă și apasă „Afiseaza”. Eticheta devine „Salut, Mara!”. Șterge numele și apasă iar: eticheta devine „Scrie un nume”. Închide fereastra din butonul de închidere al sistemului. Modul --test verifică doar textele returnate de funcție, nu așezarea, evenimentele, culorile sau compatibilitatea ferestrei.

Salvează codul ca [`14_salut.py`](https://github.com/nutrina/curs-python/blob/main/lectii/14-tkinter-fereastra-eticheta-buton-si-caseta/exemple/14_salut.py) (vezi cap. 1).

```python
import sys

def mesaj(nume):
    nume = nume.strip()
    if nume == "":
        return "Scrie un nume"
    return "Salut, " + nume + "!"

if "--test" in sys.argv:
    print(mesaj(" Mara "))
    print(mesaj("   "))
else:
    import tkinter as tk

    def actualizeaza():
        rezultat.config(text=mesaj(caseta.get()))

    fereastra = tk.Tk()
    fereastra.title("Salut")
    tk.Label(fereastra, text="Numele tau:").pack()
    caseta = tk.Entry(fereastra)
    caseta.pack()
    tk.Button(fereastra, text="Afiseaza", command=actualizeaza).pack()
    rezultat = tk.Label(fereastra, text="Astept numele")
    rezultat.pack()
    fereastra.mainloop()
```

macOS/Linux: `python3 14_salut.py`. Windows: `py -3 14_salut.py` (sau `python 14_salut.py` dacă așa ai pornit Python în cap. 1).

**Probă 1** — test fără fereastră: macOS/Linux: `python3 14_salut.py --test`. Windows: `py -3 14_salut.py --test` (sau `python 14_salut.py --test` dacă așa ai pornit Python în cap. 1).

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Salut, Mara!
Scrie un nume
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice cum se schimbă eticheta dacă apeși de două ori, întâi cu „ Ioana ” în casetă, apoi după ce o golești. Control: la lansare eticheta este „Astept numele”; editarea singură încă nu schimbă eticheta. Fără GUI, schimbă datele din ramura --test. Indiciu: caseta este citită în funcția butonului.
2. Depanează: imaginează-ți că linia rezultat.pack() lipsește. Ce control nu apare? Restaurează linia și verifică prin lansare; textul rezultat trebuie să fie vizibil înainte și după click. Fără GUI, marchează drept predicție. Indiciu: a construi un obiect nu înseamnă a-l așeza.
3. Adaptează fereastra într-un mesaj de bun venit la club. Teste pentru noua funcție: " Ana " → „Bun venit, Ana!”; "" → „Completeaza numele”. Folosește --test, apoi testează clickul dacă ai sesiune grafică. Indiciu: păstrează funcția separată de controale.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce poți confirma fără fereastră și ce nu? Poți explica diferența dintre command=actualizeaza și a scrie un apel cu paranteze?

# Lecția 15 — Tkinter: grilă, pânză și casetă multilinie

**Săptămâna din planificare:** S16



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Așezi controale în Frame-uri, citești text multilinie, desenezi și afișezi un mesaj de dialog. Reia Tk, mainloop și verificarea mediului din cap. 14.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Frame grupează controale. grid(row=..., column=...) le așază pe rânduri și coloane, numerotate de la 0.
    - Nu combina pack și grid pentru copii ai aceluiași părinte.
    - În exemplu, cele două Frame-uri sunt puse cu pack în fereastră; în primul, controalele sunt puse cu grid.
    - În al doilea, place(x=..., y=...) așază o etichetă după coordonate în pixeli, utile când zona are dimensiune cunoscută; la redimensionare nu se adaptează automat.

- Text primește mai multe linii.
    - Pentru get("1.0", "end-1c"), poziția 1.0 înseamnă începutul liniei 1, coloana 0, iar end-1c exclude newline-ul final adăugat de Tk.
    - Canvas este suprafața de desen. create_rectangle primește colțurile (x1, y1, x2, y2), originea fiind stânga sus. delete("all") șterge desenele vechi. messagebox.showinfo deschide un dialog; îl închizi cu OK.
    - Textul dintre ghilimele cu \n reprezintă o trecere la rând nou; splitlines() îl împarte în linii, fără să păstreze separatorii.

- Când vrei alt control, consultă python3 -m pydoc tkinter.Text sau py -3 -m pydoc tkinter.Text (cap. 13) și caută metoda cu semnătura ei.
    - Nu presupune că Entry și Text au aceiași parametri la get.

- În `from tkinter import messagebox`, imporți direct componenta `messagebox`, așa că poți scrie `messagebox.showinfo(...)` fără prefixul `tk.`.
    - Pentru exemplul fără fereastră nu se execută acest import.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aplicația desenează o bară de 30 pixeli pentru fiecare dintre primele cel mult 5 linii nealbe ale unei notițe. Lansează normal, scrie „apa”, Enter, apoi „sol” și apasă „Deseneaza”: bara pornește la x = 10 și se termină la x = 70, iar dialogul anunță 2 linii. Dacă ștergi tot și apeși, bara dispare și dialogul anunță 0. Modul --test compară calculul de linii și lungimi; nu deschide dialoguri și nu verifică desenarea.

Salvează codul ca [`15_notite.py`](https://github.com/nutrina/curs-python/blob/main/lectii/15-tkinter-grila-panza-si-caseta-multilinie/exemple/15_notite.py) (vezi cap. 1).

```python
import sys

def numara(text):
    linii = 0
    for linie in text.splitlines():
        if linie.strip() != "":
            linii = linii + 1
    return linii

def latime(linii):
    return 30 * min(linii, 5)

if "--test" in sys.argv:
    n = numara("apa\n\nsol")
    print("Linii si pixeli:", n, latime(n))
    print("Gol:", numara("  "), latime(0))
    print("Limita:", latime(6))
else:
    import tkinter as tk
    from tkinter import messagebox

    def deseneaza():
        n = numara(caseta.get("1.0", "end-1c"))
        panza.delete("all")
        if n > 0:
            panza.create_rectangle(10, 10, 10 + latime(n), 34, fill="skyblue")
        messagebox.showinfo("Notita", "Linii: " + str(n))

    fereastra = tk.Tk()
    fereastra.title("Notite de teren")
    intrare = tk.Frame(fereastra)
    intrare.pack()
    caseta = tk.Text(intrare, width=28, height=5)
    caseta.grid(row=0, column=0)
    tk.Button(intrare, text="Deseneaza", command=deseneaza).grid(row=1, column=0)
    legenda = tk.Frame(fereastra, width=190, height=30)
    legenda.pack()
    tk.Label(legenda, text="Maximum 5 linii pe bara").place(x=4, y=4)
    panza = tk.Canvas(fereastra, width=190, height=45, bg="white")
    panza.pack()
    fereastra.mainloop()
```

macOS/Linux: `python3 15_notite.py`. Windows: `py -3 15_notite.py` (sau `python 15_notite.py` dacă așa ai pornit Python în cap. 1).

**Probă 1** — test fără fereastră: macOS/Linux: `python3 15_notite.py --test`. Windows: `py -3 15_notite.py --test` (sau `python 15_notite.py --test` dacă așa ai pornit Python în cap. 1).

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Linii si pixeli: 2 60
Gol: 0 0
Limita: 150
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice numărul de linii și lungimea barei pentru un text cu 6 linii nealbe și una goală. Control: cu 5 linii nealbe bara este deja la 150 pixeli. Fără GUI, adaugă un apel în --test. Indiciu: numără toate liniile nealbe, dar plafonează doar bara.
2. Mută butonul în dreapta casetei. În fereastră, verifică să fie pe același rând și clickul să afișeze în continuare „Linii: 2” pentru două linii. Fără GUI notează coordonatele dorite. Indiciu: păstrează grid și schimbă poziția, nu părintele.
3. Adaptează funcția latime la 20 pixeli pentru fiecare dintre primele maximum 4 linii. Teste în --test: 0 → 0, 3 → 60, 6 → 80. Opțional: actualizează și legenda ferestrei. Indiciu: numara nu depinde de scara desenului.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce părinte are Text? Unde verifici formatul indexului său? Poți separa calculul barei de afișarea în Canvas?

# Lecția 16 — Fișiere text: deschizi, citești și închizi

**Săptămâna din planificare:** S17



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Înțelegi diferența dintre un fișier salvat și obiectul Python care îl citește. Reia editarea UTF-8 din cap. 1 și metodele din cap. 12.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Fișierul păstrează datele pe disc după terminarea programului. open("izvor16.txt", "r", encoding="utf-8") caută fișierul în folderul curent al terminalului, îl deschide pentru citire (r) și întoarce un obiect text de tip TextIOWrapper.
    - Dacă fișierul lipsește, vezi FileNotFoundError: verifică directorul, numele și extensia.
    - UTF-8 stabilește cum se transformă octeții în caractere; folosește aceeași codare la salvare și la citire.

- readline() transferă o linie (cu trecerea la rând nou dacă există).
    - Când nu mai sunt date, întoarce șirul gol ""; o linie goală din fișier are de obicei conținutul "\n". read() citește tot ce a mai rămas, nu reia de la început. strip() îndepărtează spațiile și trecerile la rând nou din ambele capete. close() închide obiectul, nu șterge fișierul.
    - Nu apela read după close: nu mai ai o conexiune deschisă.
    - În cap. 17 vei folosi with pentru închidere și în caz de eroare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Creează fișierul de date din chenarul de mai jos lângă program. Prima citire consumă numai „Izvor”; a doua ia cele două rânduri rămase. print poate afișa un text care are înăuntru un rând nou. Nu tastezi numele fișierului ca intrare a programului.

Salvează în UTF-8 fișierul de date [`izvor16.txt`](https://github.com/nutrina/curs-python/blob/main/lectii/16-fisiere-text-deschizi-citesti-si-inchizi/exemple/izvor16.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
Izvor
Apă limpede
Piatră netedă
```

Salvează codul ca [`16_citire.py`](https://github.com/nutrina/curs-python/blob/main/lectii/16-fisiere-text-deschizi-citesti-si-inchizi/exemple/16_citire.py) (vezi cap. 1).

```python
fisier = open("izvor16.txt", "r", encoding="utf-8")
titlu = fisier.readline()
rest = fisier.read()
fisier.close()
print("Titlu:", titlu.strip())
print("Continut:")
print(rest.strip())
```

macOS/Linux: `python3 16_citire.py`. Windows: `py -3 16_citire.py` (sau `python 16_citire.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Titlu: Izvor
Continut:
Apă limpede
Piatră netedă
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice ce se afișează după „Continut:” dacă mai adaugi „Frunză” la final. Control: titlul rămâne Izvor. Indiciu: read începe de unde a rămas readline.
2. Într-o copie a programului scrie izmvor16.txt în open, apoi repară eroarea citind numele solicitat din mesaj. Test: titlul trebuie să apară fără eroare după reparație. Indiciu: greșeala este la calea relativă, nu la UTF-8.
3. Creează un fișier cu exact trei linii de text și scrie un program care afișează a doua linie, fără spațiile de la capete. Teste: linii A, „  B  ”, C → B; linii A, linie goală, C → rând gol afișat. Indiciu: fiecare readline avansează o poziție.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce se întâmplă cu poziția de citire după readline? De ce fișierul rămâne în folder după close?

# Lecția 17 — Curățarea datelor și scrierea unui raport

**Săptămâna din planificare:** S18



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Parcurgi datele linie cu linie, le validezi, scrii alt fișier și lași închiderea în seama lui with. Reia fișierele din cap. 16, validarea din cap. 2.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- with open(...) as sursa: deschide fișierul și asociază obiectul numelui sursa; îl închide automat când ieși din bloc, inclusiv dacă apare o eroare în bloc. for linie in sursa: citește pe rând liniile, fără să încarce întregul fișier într-un singur text.
    - Pentru pregătirea datelor, întâi aplici strip(), apoi validezi textul curățat, apoi convertești.
    - Aici acceptăm una până la trei cifre ASCII pe linie, inclusiv 0; liniile goale sunt socotite respinse.

- Modul w deschide pentru scriere și golește un fișier existent cu acel nume; modul a adaugă la sfârșit.
    - Nu deschide datele sursă cu w. write primește text și nu pune singur \n.
    - După închidere, deschide raportul cu editorul și verifică liniile.
    - Opțional, explorează metoda writelines prin python3 -m pydoc io.TextIOWrapper (Windows: py -3 -m pydoc io.TextIOWrapper); numele nu înseamnă că adaugă singură newline după fiecare text.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Creează sursa în același folder. Primul și al treilea rând dau valori sigure, iar „eroare” este numărat separat. Programul compune raport17.txt după ce termină citirea; nu modifica un fișier important cu acest nume. În terminal vezi doar confirmarea, nu conținutul; deschide și raportul rezultat în editor.

Salvează în UTF-8 fișierul de date [`probe17.txt`](https://github.com/nutrina/curs-python/blob/main/lectii/17-curatarea-datelor-si-scrierea-unui-raport/exemple/probe17.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
 12
eroare
7
```

Salvează codul ca [`17_raport.py`](https://github.com/nutrina/curs-python/blob/main/lectii/17-curatarea-datelor-si-scrierea-unui-raport/exemple/17_raport.py) (vezi cap. 1).

```python
total = 0
respinse = 0
with open("probe17.txt", "r", encoding="utf-8") as sursa:
    for linie in sursa:
        text = linie.strip()
        if len(text) <= 3 and text.isascii() and text.isdecimal():
            total = total + int(text)
        else:
            respinse = respinse + 1
with open("raport17.txt", "w", encoding="utf-8") as raport:
    raport.write("Total: " + str(total) + "\n")
    raport.write("Respinse: " + str(respinse) + "\n")
print("Raport salvat")
```

macOS/Linux: `python3 17_raport.py`. Windows: `py -3 17_raport.py` (sau `python 17_raport.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Raport salvat
```

Conținutul așteptat în `raport17.txt` (în folderul curent):

```text
Total: 19
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește total și respinse pentru linii 0, x și 3, în această ordine. Control: 0 nu este respins. Indiciu: judecă textul curățat, nu valoarea ca număr.
2. Modifică programul ca să scrie și numărul liniilor acceptate. Teste: sursa inițială → „Acceptate: 2”; o sursă numai cu „eroare” → „Acceptate: 0”. Indiciu: actualizează contorul în aceeași ramură cu totalul.
3. Scrie un program care transferă doar numerele valide într-un nou fișier, câte unul pe linie, fără spații. Test: intrările „  5 ”, „x”, „0” produc două linii 5 și 0. Indiciu: poți pune un bloc with în interiorul celuilalt, cu nume diferite pentru cele două obiecte.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce se întâmplă dacă deschizi din greșeală sursa în modul w? Care bloc controlează când se închide raportul?

# Lecția 18 — Evaluare: obiecte, interfață și fișiere

**Săptămâna din planificare:** S19



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Demonstrezi că separi datele de afișare și că alegi metodele potrivite pentru obiecte și fișiere. Reia cap. 12, 14, 16–17. Lucrează circa 30 de minute la sarcini după exemplul distinct.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Când alegi între consolă, fereastră și fișier, pornește de la ce ai nevoie: o intrare punând rapid o întrebare, o acțiune la click sau date păstrate între rulări.
    - În toate variantele poți testa separat o funcție care primește date și întoarce un rezultat.
    - Într-o cerință cu fișier, notează calea relativă, modul de deschidere și locul validării.
    - Pentru un obiect, verifică dacă membrul cerut este atribut sau metodă.
    - Dacă nu ai mediu grafic, descrie interacțiunea și testează funcția ca la cap. 14; nu raporta clickuri ca executate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: numără linii de observații care nu sunt goale. Metoda strip oferă un text fără spații la margini; după linia goală, contorul nu se schimbă. Nicio casetă sau conversie numerică nu este necesară.

Salvează în UTF-8 fișierul de date [`jurnal18.txt`](https://github.com/nutrina/curs-python/blob/main/lectii/18-evaluare-obiecte-interfata-si-fisiere/exemple/jurnal18.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
Lumină

Frunze
```

Salvează codul ca [`18_antrenament.py`](https://github.com/nutrina/curs-python/blob/main/lectii/18-evaluare-obiecte-interfata-si-fisiere/exemple/18_antrenament.py) (vezi cap. 1).

```python
def numara_observatii(nume):
    total = 0
    with open(nume, "r", encoding="utf-8") as jurnal:
        for linie in jurnal:
            if linie.strip() != "":
                total = total + 1
    return total

print("Observatii:", numara_observatii("jurnal18.txt"))
```

macOS/Linux: `python3 18_antrenament.py`. Windows: `py -3 18_antrenament.py` (sau `python 18_antrenament.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Observatii: 2
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru o dată datetime.date(2027, 6, 18), notează ce solicită expresiile .day și .isoformat(), apoi testează în editor. Control suplimentar: pentru 1 iunie, day trebuie să fie 1; afișarea ISO trebuie să păstreze două poziții pentru zi. Indiciu: o expresie cere un atribut, cealaltă execută o metodă.
2. Depanează o casetă Entry al cărei buton arată mereu textul citit înainte de mainloop. Descrie unde trebuie mutat apelul get și testează cu A la primul click și B la al doilea; eticheta trebuie să urmeze ambele schimbări. Fără GUI, testează funcția care produce textul pentru A și B și explică ordinea evenimentelor. Indiciu: clickul, nu lansarea, hotărăște momentul citirii.
3. Construiește o funcție care primește numele unui fișier cu valori candidate și întoarce câte sunt cifre ASCII singure între 0 și 9, după strip. Teste: linii „ 3 ”, „+”, „10”, „0” → 2; fișier gol → 0; o singură linie „8” → 1. Indiciu: verifică formatul după curățare și numără doar liniile acceptate.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai notat intrări și rezultate observate, inclusiv cazul gol? Pentru interfață, ai consemnat explicit dacă ai rulat fereastra sau doar calculul?

# Lecția 19 — Liste: ordine, poziții și moduri de acces

**Săptămâna din planificare:** S20



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi observațiile ca listă și explici diferența dintre accesul direct și cel secvențial. Ai folosit o listă ca argument în cap. 11 și poziția unui caracter în cap. 4.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă, ca model conceptual, are elemente într-o ordine: poziția poate reprezenta timpul sau ordinea unei măsurători.
    - Repetițiile sunt permise și lista poate fi goală.
    - Dacă știi poziția și modelul oferă acces direct, ceri elementul de acolo fără să treci prin toți predecesorii.
    - Un flux citit numai în ordine oferă acces secvențial: pentru a atinge a patra observație, treci mai întâi prin primele trei.
    - În Python, lista permite acces direct, iar un fișier parcurs cu for, ca în cap. 17, oferă o vedere secvențială.

- Într-o listă Python, lista[0] este primul element, iar lista[len(lista) - 1] este ultimul dacă lista nu e goală.
    - Un index nevalid produce IndexError; [] nu are index 0. for valoare in lista: vizitează valorile în ordine; nu îți dă automat poziția.
    - Dacă ai nevoie și de poziție, folosește for i in range(0, len(lista)): și accesează lista[i].
    - Numărul unei zile începe la 1 în poveste, indexul Python la 0: ziua este i + 1.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Valorile reprezintă numărul de frunze observate în cinci zile. Pentru ziua 3, accesul direct citește indexul 2. Pentru a afla toate zilele cu minimum 4 frunze, trebuie să examinezi fiecare valoare; o valoare repetată nu anulează una dintre zile.

Salvează codul ca [`19_frunze.py`](https://github.com/nutrina/curs-python/blob/main/lectii/19-liste-ordine-pozitii-si-moduri-de-acces/exemple/19_frunze.py) (vezi cap. 1).

```python
frunze = [2, 4, 4, 1, 5]
zi = 3
print("In ziua 3:", frunze[zi - 1])
for i in range(0, len(frunze)):
    if frunze[i] >= 4:
        print("Zi cu cel putin 4:", i + 1)
```

macOS/Linux: `python3 19_frunze.py`. Windows: `py -3 19_frunze.py` (sau `python 19_frunze.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
In ziua 3: 4
Zi cu cel putin 4: 2
Zi cu cel putin 4: 3
Zi cu cel putin 4: 5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru [5, 1, 5, 2], prezice rezultatul listei la indexul 2 și zilele care ating pragul 4. Control: pentru [4] există o singură zi eligibilă, ziua 1. Indiciu: numără pozițiile începând cu zero, zilele începând cu unu.
2. Schimbă linia de acces direct ca să afișeze valoarea din ultima zi, cu o etichetă potrivită, nu „In ziua 3”. Tratează lista goală prin mesajul „Fara zile”. Teste: [2, 4, 1] → 1; [] → mesaj. Indiciu: testează len înainte de accesul la index.
3. Scrie un program care afișează zilele în care valoarea a crescut față de ziua precedentă. Teste: [2, 4, 4, 1, 5] → zilele 2 și 5; [4] → nicio zi. Indiciu: pornește de la a doua poziție și compară cu vecinul din stânga.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă știi indexul, când are sens accesul direct? Dacă vrei toate pozițiile care îndeplinesc o condiție, de ce nu ajunge o singură accesare?

# Lecția 20 — Parcurgere fără memorarea tuturor valorilor

**Săptămâna din planificare:** S21



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Prelucrezi un flux de măsurători și alegi ce informații păstrezi. Reia bucla din cap. 3 și parcurgerea secvențială din cap. 19.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Dacă ai nevoie numai de sumă și maxim, nu trebuie să păstrezi toate datele.
    - Un acumulator păstrează suma de până acum.
    - Pentru maxim la valori care pot fi și negative, inițializează-l cu prima valoare citită, nu cu 0.
    - Următoarele valori pot schimba maximul sau îl pot lăsa la fel.
    - Aceasta este o parcurgere în O(n) timp și O(1) spațiu suplimentar în modelul în care un întreg ocupă o unitate.
    - Dacă vrei să refolosești datele în altă ordine, o listă de n poziții consumă O(n) spațiu pentru stocare, dar permite acces ulterior.

- În exemplu citim întâi numărul n între 0 și 20, apoi exact n întregi (acceptăm și minus), câte unul pe linie.
    - Presupunem că intrarea respectă formatul; dacă vezi ValueError ai dat text neconvertibil, iar dacă programul așteaptă, probabil îi mai lipsește o linie.
    - Pentru n = 0 nu citim alte linii și nu definim maximul.
    - În for i in range(1, n), i numără câte poziții mai vizitezi; prima valoare a fost deja citită.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Simulezi un flux de temperaturi. După prima valoare, suma și maximul sunt ambele −4. La −2 maximul devine −2, la −9 rămâne −2; totalul se schimbă la fiecare pas. Consola nu afișează cereri: tastează pe rând fiecare linie din intrare.

Salvează codul ca [`20_flux.py`](https://github.com/nutrina/curs-python/blob/main/lectii/20-parcurgere-fara-memorarea-tuturor-valorilor/exemple/20_flux.py) (vezi cap. 1).

```python
n = int(input())
if n == 0:
    print("Fara date")
else:
    prima = int(input())
    total = prima
    maxim = prima
    for i in range(1, n):
        x = int(input())
        total = total + x
        if x > maxim:
            maxim = x
    print("Total:", total)
    print("Maxim:", maxim)
```

macOS/Linux: `python3 20_flux.py`. Windows: `py -3 20_flux.py` (sau `python 20_flux.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
3
-4
-2
-9
```

Rezultat în terminal:

```text
Total: -15
Maxim: -2
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Fara date
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
1
-7
```

Rezultat în terminal:

```text
Total: -7
Maxim: -7
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Ține evidența perechii (total, maxim) când n = 4, cu valorile 2, 2, 1, 5. Control: la primele două valori egale, maximul nu se schimbă. Indiciu: tabelul începe deja după citirea primei valori.
2. Într-o copie inițializează maxim la 0 și rulează un test cu numai valori negative. Repară până când pentru -4, -2, -9 maximul redevine -2. Indiciu: maximul este întotdeauna una dintre valorile observate.
3. Construiește un program care calculează minimul și numărul măsurătorilor de sub 0, fără listă. Teste: [−2, 0, −1] → minim −2, două sub 0; [5] → minim 5, zero sub 0; n = 0 → mesaj. Indiciu: ia în calcul și prima valoare când numeri negativele.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți afișa apoi toate temperaturile în ordine inversă fără să le fi păstrat sau să le recitești? Ce compromis ai ales în exemplu?

# Lecția 21 — Frecvențe: stochezi numărul aparițiilor

**Săptămâna din planificare:** S22



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi o distribuție pentru categorii numerotate. Reia accesul la poziții din cap. 19 și ideea de contor din cap. 20.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă de frecvențe ține la poziția k numărul de apariții ale valorii k.
    - O poziție de frecvență nu spune unde s-a aflat valoarea în lista originală.
    - Dacă ai categorii 0, 1, 2, 3, aloci [0, 0, 0, 0].
    - Pentru un x valid, frecvente[x] = frecvente[x] + 1 actualizează o singură poziție.
    - Validarea înainte de indexare este importantă: 4 nu are loc în listă, iar -1 ar însemna în Python ultima poziție, nu o categorie validă.

- Dacă n observații sunt parcurse și ai k categorii, inițializarea și afișarea pot costa O(k), actualizările O(n), iar lista ocupă O(k) spațiu.
    - Poți calcula frecvențe și dintr-un flux, fără să păstrezi lista originală.
    - În exemplu păstrăm lista ca să poți vedea ordinea inițială; construim separat distribuția.
    - Verificarea utilă: suma frecvențelor plus numărul de coduri respinse trebuie să refacă totalul observațiilor.

- Operatorul `<` înseamnă „strict mai mic”.
    - Dacă lista are 4 poziții, ultimul index este 3: condiția `x < len(frecvente)` acceptă 3, dar nu 4.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Datele sunt coduri de culoare 0–3, introduse în cod. Primul 2 schimbă poziția 2 de la 0 la 1; al doilea 2 o schimbă la 2. Codul 4 nu actualizează nicio categorie.

Salvează codul ca [`21_culori.py`](https://github.com/nutrina/curs-python/blob/main/lectii/21-frecvente-stochezi-numarul-aparitiilor/exemple/21_culori.py) (vezi cap. 1).

```python
coduri = [2, 0, 2, 3, 4]
frecvente = [0, 0, 0, 0]
respinse = 0
for x in coduri:
    if 0 <= x and x < len(frecvente):
        frecvente[x] = frecvente[x] + 1
    else:
        respinse = respinse + 1
for k in range(0, len(frecvente)):
    print("Cod", k, ":", frecvente[k])
print("Respinse:", respinse)
```

macOS/Linux: `python3 21_culori.py`. Windows: `py -3 21_culori.py` (sau `python 21_culori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Cod 0 : 1
Cod 1 : 0
Cod 2 : 2
Cod 3 : 1
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește lista de frecvențe după fiecare valoare din [1, 3, 1, −1]. Control: la final apare o singură valoare respinsă. Indiciu: fiecare actualizare schimbă doar o poziție.
2. Extinde codurile la 0–4. Test: datele inițiale dau și „Cod 4 : 1”, iar „Respinse: 0”. Indiciu: condiția folosește deja lungimea listei; unde stabilești lungimea?
3. Afișează categoria cea mai frecventă dintre cele existente. La egalitate afișează codul mai mic; la nicio observație validă afișează un mesaj. Teste: [2, 2, 1] → 2; [1, 2] → 1; [−1, 9] → mesaj. Indiciu: după numărare, caută maximul frecvențelor în ordine de cod și păstrează prima poziție la egalitate.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți găsi ordinea datelor inițiale din distribuție? Dă două ordini diferite care produc aceleași frecvențe.

# Lecția 22 — Clasa list și operatorii ei

**Săptămâna din planificare:** S23



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești indexare, apartenență, concatenare, multiplicare și comparație. Reia modelul conceptual din cap. 19 și obiectele din cap. 12.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Clasa predefinită list păstrează elementele în ordine și permite modificări. [] și list() creează liste goale.
    - Pentru o listă nevidă, a[-1] este ultimul element, a[-2] penultimul dacă există. a[i] = valoare schimbă o poziție existentă, nu adaugă una nouă. x in a întreabă dacă valoarea apare măcar o dată; x not in a este neapartenența.
    - Rezultatele sunt True/False.

- a + b creează o listă nouă cu elementele din a urmate de b; nu adună pe perechi. a * 2 repetă elementele în aceeași ordine într-o listă nouă.
    - Cu liste de întregi, a == b verifică aceeași lungime și aceleași valori în aceleași poziții.
    - Comparația < este lexicografică: prima pereche diferită decide; dacă una este începutul celeilalte, cea mai scurtă vine prima. [2, 9] < [3, 0] este True chiar dacă 9 > 0.
    - Azi folosim numai elemente întregi; repetarea listelor care conțin alte liste nu copiază acele obiecte.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Codurile identifică parcele, nu cantități de adunat. La concatenare rămân două apariții distincte ale lui 3. Compararea listelor vizitează primul element; nu compară totalurile.

Salvează codul ca [`22_operatori.py`](https://github.com/nutrina/curs-python/blob/main/lectii/22-clasa-list-si-operatorii-ei/exemple/22_operatori.py) (vezi cap. 1).

```python
luni = [2, 3]
marti = [3, 5]
impreuna = luni + marti
print("Ordine:", impreuna)
print("Ultimul:", impreuna[-1])
print("Are 3:", 3 in impreuna)
print("Lipseste 4:", 4 not in impreuna)
print("Program repetat:", luni * 2)
print("Luni precede marti:", luni < marti)
print("Identice:", luni == marti)
```

macOS/Linux: `python3 22_operatori.py`. Windows: `py -3 22_operatori.py` (sau `python 22_operatori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Ordine: [2, 3, 3, 5]
Ultimul: 5
Are 3: True
Lipseste 4: True
Program repetat: [2, 3, 2, 3]
Luni precede marti: True
Identice: False
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice comparațiile == și < între [2, 3] și [2, 3, 1], apoi rulează. Control suplimentar: [2, 3] == [3, 2] este False. Indiciu: contează ordinea, nu numai valorile prezente.
2. Schimbă unul dintre coduri în lista impreuna prin indexare și verifică dacă listele inițiale de întregi s-au schimbat. Test: după atribuirea 8 la indexul 0, impreuna începe cu 8, iar luni începe tot cu 2. Indiciu: + a creat altă listă.
3. Construiește o listă de patrulare care repetă două trasee concatenate de două ori. Afișează dacă lipsește codul 7, fără să tipărești o valoare dintr-o listă goală. Teste: [1] și [7, 2] → [1, 7, 2, 1, 7, 2], lipsă False; [] și [] → [], lipsă True. Indiciu: repetă rezultatul concatenării, nu doar ultimul traseu.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Diferențiază a[0], 0 in a și a * 2. Care dintre ele întoarce un răspuns adevărat/fals, nu un element sau o listă?

# Lecția 23 — Metode: cauți, inserezi și ștergi

**Săptămâna din planificare:** S24



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modifici o listă de sarcini fără să confunzi valoarea cu poziția. Reia membrii și apelurile din cap. 12 și indexarea din cap. 22.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- a.index(valoare) întoarce indexul primei apariții; dacă valoarea lipsește, produce ValueError.
    - Verifică întâi cu in dacă nu ești sigur. a.count(valoare) numără toate aparițiile (0 dacă nu găsește). a.append(valoare) pune un element la final. a.insert(i, valoare) inserează înaintea poziției i; pozițiile următoare se mută spre dreapta. a.pop(i) elimină elementul de la indexul i și îl întoarce; pozițiile următoare se mută la stânga.
    - Nu apela pop cu index nevalid; a.pop() fără argument scoate ultimul element dintr-o listă nevidă.

- append și insert modifică lista, dar întorc None.
    - Dacă scrii a = a.append(...), numele a ajunge să desemneze None, nu lista.
    - După o inserare sau ștergere, verifică indexul înainte de a reutiliza una dintre pozițiile notate anterior.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai o coadă de observații reprezentate prin coduri. Inițial, prima apariție a lui 8 are indexul 0. După inserarea lui 6 la 1, valoarea 4, care era la indexul 1, ajunge la 2. Acolo o scoatem și o raportăm.

Salvează codul ca [`23_coada.py`](https://github.com/nutrina/curs-python/blob/main/lectii/23-metode-cauti-inserezi-si-stergi/exemple/23_coada.py) (vezi cap. 1).

```python
coada = [8, 4, 8]
if 8 in coada:
    print("Primul 8:", coada.index(8))
print("Aparitii 8:", coada.count(8))
coada.insert(1, 6)
coada.append(9)
scos = coada.pop(2)
print("Scos:", scos)
print("Ramas:", coada)
```

macOS/Linux: `python3 23_coada.py`. Windows: `py -3 23_coada.py` (sau `python 23_coada.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Primul 8: 0
Aparitii 8: 2
Scos: 4
Ramas: [8, 6, 8, 9]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Desenează coada după fiecare modificare, notând indexul fiecărui 8. Control: după append, 9 este ultimul. Indiciu: recalculează pozițiile imediat după insert.
2. Într-o copie înlocuiește coada.append(9) cu coada = coada.append(9). Notează eroarea la pop, apoi repară. Test: rămâne [8, 6, 8, 9]. Indiciu: separă efectul asupra listei de valoarea returnată.
3. Construiește un program care scoate numai primul cod 5 dacă există și apoi afișează câte coduri 5 au rămas. Teste: [1, 5, 2, 5] → [1, 2, 5], 1; [1, 2] → aceeași listă, 0. Indiciu: găsește poziția doar după verificarea prezenței.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă a.pop(2) e valid, 2 este valoare sau index? Ce întoarce index(2) atunci când valoarea 2 există?

# Lecția 24 — Copii, ordine și metode noi

**Săptămâna din planificare:** S25



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrezi originalul, sortezi o copie și alegi corect între metode care lucrează pe loc sau întorc o altă listă.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- b = a nu copiază lista: cele două nume se referă la același obiect. b = a.copy() creează o listă nouă la exterior.
    - Pentru liste de întregi, poți schimba o poziție din b fără să afectezi a.
    - Dacă o listă conține la rândul ei alte liste, copy nu duplică obiectele din interior (copie superficială).

- b.sort() ordonează lista b pe loc și întoarce None, asemenea lui append. sorted(a) întoarce o listă sortată nouă și păstrează a.
    - Ambele sortează crescător implicit; poți cere reverse=True pentru ordine descrescătoare. b.reverse() doar inversează ordinea actuală, deci nu sortează. b.remove(x) șterge prima apariție după valoare, nu după index; produce ValueError dacă x lipsește.
    - Pentru o metodă nouă, consultă python3 -m pydoc list (Windows: py -3 -m pydoc list), apoi verifică printr-un test mic dacă modifică originalul sau ce întoarce.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lista inițială conține măsurători în ordine cronologică. Faci o copie pentru ordonare. Pozițiile se mută doar în copie; remove(7) șterge un singur 7, chiar dacă sunt două.

Salvează codul ca [`24_copie.py`](https://github.com/nutrina/curs-python/blob/main/lectii/24-copii-ordine-si-metode-noi/exemple/24_copie.py) (vezi cap. 1).

```python
masuratori = [7, 2, 7, 4]
ordonate = masuratori.copy()
ordonate.sort()
print("Cronologic:", masuratori)
print("Crescator:", ordonate)
print("Descrescator:", sorted(masuratori, reverse=True))
ordonate.remove(7)
print("Fara primul 7:", ordonate)
```

macOS/Linux: `python3 24_copie.py`. Windows: `py -3 24_copie.py` (sau `python 24_copie.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Cronologic: [7, 2, 7, 4]
Crescator: [2, 4, 7, 7]
Descrescator: [7, 7, 4, 2]
Fara primul 7: [2, 4, 7]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice rezultatul lui reverse pe o copie a lui [3, 1, 2], apoi compară cu sort. Control: ambele trebuie să păstreze aceleași trei valori. Indiciu: inversarea mută ultima valoare la început indiferent de mărime.
2. Într-o copie înlocuiește masuratori.copy() cu masuratori. Verifică ce se schimbă și repară. Test: linia „Cronologic” trebuie să redevină [7, 2, 7, 4]. Indiciu: două nume nu înseamnă două obiecte.
3. Scrie un program care afișează cele mai mari două valori, în ordine descrescătoare, chiar dacă sunt egale, fără să modifice lista inițială. Dacă sunt sub două valori, afișează un mesaj. Teste: [4, 9, 9, 1] → 9 și 9; [4] → mesaj. Indiciu: verifică mai întâi lungimea, apoi lucrează cu o copie ordonată.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai alege sort sau sorted dacă trebuie să păstrezi ordinea cronologică și ai nevoie și de clasament? Justifică alegerea și numește alternativa cu copy.

# Lecția 25 — Atelier: curățarea unei liste de observații

**Săptămâna din planificare:** S26



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Combini metode asupra listelor și decizi dacă o etapă trebuie să modifice sursa. Reia validarea (cap. 2), append (cap. 23), sortare și copii (cap. 24).

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Când cureți date, precizează regula înainte de a schimba lista.
    - În exemplu, valorile plauzibile sunt între 0 și 30 inclusiv și sunt păstrate cu repetiții.
    - Pentru a păstra ordinea lor cronologică, adaugă datele acceptate într-o listă nouă.
    - Nu șterge elemente dintr-o listă chiar în bucla care vizitează acea listă: pozițiile se mută și poți sări peste elemente.
    - Dacă vrei și ordine de mărime, creează încă o listă prin sorted.
    - Plătești memorie pentru copiile suplimentare, dar poți compara rezultatul cu sursa.

- a.count(x) scanează lista; dacă îl apelezi pentru fiecare valoare dintr-o listă cu n elemente, poți ajunge la O(n²).
    - Dacă valorile au domeniu mic, o listă de frecvențe (cap. 21) poate fi mai potrivită pentru toate numărările.
    - Aici căutăm doar un cod, deci o singură numărare este suficientă.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrezi temperaturi simulate din intervalul cerut. Datele 31 și −1 nu se copiază; repetarea lui 18 se păstrează. Valoarea 31 nu poate afecta clasamentul.

Salvează codul ca [`25_curatare.py`](https://github.com/nutrina/curs-python/blob/main/lectii/25-atelier-curatarea-unei-liste-de-observatii/exemple/25_curatare.py) (vezi cap. 1).

```python
brut = [18, 31, 20, -1, 18, 0]
curat = []
for x in brut:
    if 0 <= x and x <= 30:
        curat.append(x)
print("Sursa:", brut)
print("Curat:", curat)
print("In ordine:", sorted(curat))
print("Aparitii 18:", curat.count(18))
```

macOS/Linux: `python3 25_curatare.py`. Windows: `py -3 25_curatare.py` (sau `python 25_curatare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Sursa: [18, 31, 20, -1, 18, 0]
Curat: [18, 20, 18, 0]
In ordine: [0, 18, 18, 20]
Aparitii 18: 2
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește lista curat la datele [−1, 30, 0, 31]. Control: ambele valori de la capetele intervalului sunt acceptate. Indiciu: condiția conține două comparații cu egalitate.
2. Adaugă un mesaj când nicio valoare nu este validă, fără a sări peste afișarea sursei. Teste: [−2, 31] → sursă și mesaj; [0] → nicio avertizare, lista curată conține 0. Indiciu: verifică lungimea după buclă.
3. Creează o listă cu valori acceptate distincte, în ordinea primei apariții. Teste: [5, 5, 2, 5, 31] → [5, 2]; [−1] → []. Indiciu: adaugă un test de neapartenență înainte de append. Opțional: explică de ce metoda poate deveni costisitoare pentru o listă mare.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce ordine păstrează lista curat și ce ordine produce sorted? Când ai nevoie de fiecare dintre ele?

# Lecția 26 — Generare prin filtrarea candidaților

**Săptămâna din planificare:** S27



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi în ordine toate valorile care îndeplinesc o proprietate. Reia %, range și append din cap. 3–5 și 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Mai întâi stabilește domeniul candidaților, apoi condiția, apoi modul în care aduni rezultatele. range(1, limita + 1) include limita, nu 0.
    - Când scanezi în ordine crescătoare și adaugi fiecare candidat cel mult o dată, nu e nevoie să sortezi și nu creezi duplicate.
    - Pentru a genera toate valorile sub condiția „multiplu de 4, dar nu de 3”, verifici atât acceptarea de către 4, cât și respingerea de către 3.

- Separă două moduri de generare: încerci fiecare întreg din interval și îl filtrezi, sau pornești direct de la multiplii lui 4. range(start, stop, pas) sare cu pas la fiecare iterație, fără a include stop.
    - Un pas pozitiv de 4 de la 4 produce doar multipli pozitivi ai lui 4.
    - Ambele metode trebuie să dea aceleași valori; a doua încearcă mai puțini candidați (în acest exemplu ambele au ordin liniar în limită).

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Cauți puncte de control pe o riglă lungă de 20 cm. Vrei marcajele din 4 în 4 cm, fără cele aliniate cu marcajele din 3 în 3 cm. La 12, a doua condiție e falsă și nu adaugi nimic.

Salvează codul ca [`26_marcaje.py`](https://github.com/nutrina/curs-python/blob/main/lectii/26-generare-prin-filtrarea-candidatilor/exemple/26_marcaje.py) (vezi cap. 1).

```python
limita = 20
marcaje = []
for x in range(1, limita + 1):
    if x % 4 == 0 and x % 3 != 0:
        marcaje.append(x)
print("Marcaje:", marcaje)
```

macOS/Linux: `python3 26_marcaje.py`. Windows: `py -3 26_marcaje.py` (sau `python 26_marcaje.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Marcaje: [4, 8, 16, 20]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru limita 13, enumeră candidații de forma 4 × k și notează care sunt acceptați. Control: 12 nu apare. Indiciu: nu confunda restul 0 cu restul diferit de 0.
2. Schimbă bucla să viziteze doar multipli ai lui 4 prin pas și elimină testul devenit redundant. Teste: limita 20 → [4, 8, 16, 20]; limita 3 → []. Indiciu: pornește de la primul multiplu pozitiv.
3. Generează toate numerele pozitive până la limită, multipli de 5 care au ultima cifră 5. Teste: 29 → [5, 15, 25]; 4 → []; 5 → [5]. Indiciu: ia ultima cifră ca în cap. 4. Opțional: găsește un pas care generează direct numai valorile bune.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce e importantă limita superioară a lui range dacă ultima valoare posibilă este chiar un marcaj eligibil?

# Lecția 27 — Generare dintr-o formulă: poziții la cădere

**Săptămâna din planificare:** S28



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o listă de termeni calculați direct din indice și păstrezi unitățile. Reia funcțiile și rotunjirea din cap. 9–10 și append din cap. 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un șir definit prin formulă îți permite să calculezi termenul cu indicele i fără să cunoști termenii anteriori.
    - Într-un model simplificat al căderii de la repaus fără rezistența aerului, distanța în metri după t secunde este 0.5 × g × t².
    - Folosim g = 9.8 m/s².
    - Alegem momentele la fiecare jumătate de secundă.
    - Evităm actualizarea repetată a timpului: pentru indicele i, timpul este i × 0.5.

- Stabilește dacă incluzi t = 0.
    - Dacă vrei cinci observații inclusiv cea inițială, folosești indicii 0, 1, 2, 3, 4.
    - Rotunjești doar pentru prezentare, după calcul.
    - Dacă ai nevoie mai târziu de calcule precise, păstrează și valorile nerotunjite în loc să te bazezi pe cele afișate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o listă de distanțe rotunjite la o zecimală. Pentru i = 3, t = 1.5 și distanța este 11.025 m înainte de rotunjire în calculul matematic. Valorile sunt pentru un model, nu pentru o măsurătoare fizică efectivă.

Salvează codul ca [`27_cadere.py`](https://github.com/nutrina/curs-python/blob/main/lectii/27-generare-dintr-o-formula-pozitii-la-cadere/exemple/27_cadere.py) (vezi cap. 1).

```python
def distanta(t):
    g = 9.8
    return 0.5 * g * t ** 2

observatii = []
for i in range(0, 5):
    timp = i * 0.5
    observatii.append(round(distanta(timp), 1))
print("Metri:", observatii)
```

macOS/Linux: `python3 27_cadere.py`. Windows: `py -3 27_cadere.py` (sau `python 27_cadere.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Metri: [0.0, 1.2, 4.9, 11.0, 19.6]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Notează momentele generate dacă limita din range devine 3. Control: pentru i = 0 distanța este 0. Indiciu: limita nu este un indice vizitat.
2. Schimbă pasul de timp la 1 secundă și generează trei observații de la repaus. Test: [0.0, 4.9, 19.6]. Indiciu: schimbă atât intervalul indicilor, cât și transformarea indicelui în secunde.
3. Generează ariile unor pătrate cu latura i cm, pentru i de la 1 la n. Teste: n = 4 → [1, 4, 9, 16]; n = 0 → []. Indiciu: păstrează ideea funcției care calculează termenul din indice, dar folosește un alt model și alte unități.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă ai nevoie doar de distanța la t = 10, e necesar să construiești toate observațiile de mai devreme? Ce face posibil răspunsul tău?

# Lecția 28 — Generare recurentă: fiecare pas depinde de trecut

**Săptămâna din planificare:** S30



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi o secvență din termeni anteriori, verifici inițializarea și explici ordinea actualizărilor. Reia while din cap. 4 și listele din cap. 19 și 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O recurență spune cum obții următorul termen din cei dinainte.
    - În șirul Fibonacci din lecție, alegem primele două valori 0 și 1; fiecare termen ulterior este suma ultimelor două.
    - Atenție: există convenții care pornesc cu 1 și 1; declară convenția înainte de testare.
    - Pentru n = 0 lista e goală, pentru n = 1 păstrezi doar primul termen.

- Ține două variabile, a pentru termenul curent și b pentru următorul.
    - Adaugi a în listă.
    - Calculezi întâi suma celor două valori vechi într-o variabilă temporară, apoi treci la perechea nouă.
    - Dacă rescrii a înainte de a calcula suma, poți aduna perechea greșită.
    - Pentru a obține toată lista stochezi n termeni; pentru a afișa doar termenul curent la fiecare pas, lista nu este necesară.
    - Aici comparăm numărul de poziții, nu dimensiunea în biți a numerelor, care cresc.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generează șapte termeni. După prima adăugare, perechea trece de la (0, 1) la (1, 1); după a doua trece la (1, 2). Condiția len(termeni) < n oprește după exact n adăugări.

Salvează codul ca [`28_recurenta.py`](https://github.com/nutrina/curs-python/blob/main/lectii/28-generare-recurenta-fiecare-pas-depinde-de-trecut/exemple/28_recurenta.py) (vezi cap. 1).

```python
n = 7
termeni = []
a = 0
b = 1
while len(termeni) < n:
    termeni.append(a)
    urmator = a + b
    a = b
    b = urmator
print("Termeni:", termeni)
```

macOS/Linux: `python3 28_recurenta.py`. Windows: `py -3 28_recurenta.py` (sau `python 28_recurenta.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Termeni: [0, 1, 1, 2, 3, 5, 8]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește perechea (a, b) pentru primele patru iterații fără să rulezi. Control: la n = 1 lista conține numai 0. Indiciu: termenul se adaugă înainte să muți perechea.
2. Într-o copie elimină temporara și încearcă secvența a = b urmată de b = a + b. Găsește un n care scoate la iveală eroarea și repară. Test: la n = 3 obții [0, 1, 1]. Indiciu: citește matematica folosind în sumă valorile vechi.
3. Modelează o populație simulată: ziua 0 are 3 indivizi, în fiecare zi numărul se dublează și apoi pierde 1; generează n zile incluzând ziua 0. Teste: n = 4 → [3, 5, 9, 17]; n = 0 → []. Indiciu: pentru această recurență ai nevoie de un singur termen precedent.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Prin ce diferă calculul unui termen aici de formula directă din cap. 27? Ce stare trebuie păstrată pentru următoarea iterație?

# Lecția 29 — Sortare prin selecția minimului

**Săptămâna din planificare:** S31



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Implementezi manual selecția minimului și justifici de ce partea stângă devine sortată. Reia indexarea (cap. 19 și 22), copiile (cap. 24) și O(n²) (cap. 3).

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- La pasul i, pozițiile anterioare conțin deja cele mai mici i valori, în ordine.
    - Cauți poziția minimului dintre i și ultima poziție inclusiv.
    - Pornești presupunând că minimul este la i; pentru fiecare j ulterior actualizezi poziția numai dacă găsești o valoare mai mică.
    - Schimbi apoi valorile de la i și de la poziția aleasă.
    - O variabilă temporară păstrează vechea valoare de la i; altfel prima atribuire o pierde.
    - Nu schimba în timpul căutării, ci doar după ce ai cercetat tot intervalul.

- Când au rămas zero sau o poziție nesortată, ai terminat.
    - Într-o listă de n elemente, faci (n − 1) + (n − 2) + … + 1 comparații, adică n(n − 1)/2, inclusiv pentru o listă deja sortată.
    - Este O(n²) timp; în afara listei sortate pe loc, algoritmul folosește O(1) spațiu suplimentar în acest model.
    - Exemplul face intenționat o copie în O(n) spațiu pentru a păstra datele inițiale.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Minimul primei zone este 1 la indexul 1; schimbul produce [1, 5, 4, 1]. La pasul doi găsești celălalt 1; la pasul trei alegi 4, deja pe poziție. Afișezi întreaga listă după fiecare poziție fixată, ca să vezi granița între partea ordonată și rest.

Salvează codul ca [`29_selectie.py`](https://github.com/nutrina/curs-python/blob/main/lectii/29-sortare-prin-selectia-minimului/exemple/29_selectie.py) (vezi cap. 1).

```python
valori = [5, 1, 4, 1]
a = valori.copy()
for i in range(0, len(a) - 1):
    poz_min = i
    for j in range(i + 1, len(a)):
        if a[j] < a[poz_min]:
            poz_min = j
    temporar = a[i]
    a[i] = a[poz_min]
    a[poz_min] = temporar
    print("Pas", i + 1, ":", a)
print("Sortata:", a)
```

macOS/Linux: `python3 29_selectie.py`. Windows: `py -3 29_selectie.py` (sau `python 29_selectie.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Pas 1 : [1, 5, 4, 1]
Pas 2 : [1, 1, 4, 5]
Pas 3 : [1, 1, 4, 5]
Sortata: [1, 1, 4, 5]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Fă un tabel cu i și poz_min după fiecare pas pentru [7, 3, 2]. Control: la primul pas minimul era la indexul 2, nu la indexul 1. Indiciu: actualizezi candidatul de mai multe ori în aceeași căutare.
2. Evită schimburile inutile atunci când poziția minimului este chiar i. Teste: rezultatul pentru [5, 1, 4, 1] rămâne [1, 1, 4, 5]; [1, 2, 3] nu mai necesită niciun schimb. Indiciu: nu pune afișarea pasului în aceeași ramură cu schimbul dacă vrei să vezi și pașii fără schimb.
3. Adaptează selecția ca să sortezi descrescător și păstrează originalul. Teste: [2, −1, 2] → [2, 2, −1]; [] → []. Indiciu: reformulează ce valoare fixezi următoarea, fără să schimbi direcția parcurgerii.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu mai cauți minimul și în partea deja fixată? Explică ce rămâne adevărat după fiecare pas.

# Lecția 30 — Sortare cu listă de frecvențe

**Săptămâna din planificare:** S32



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Reconstruiești datele în ordine din frecvențe și explici când metoda își merită memoria. Reia cap. 21 și append din cap. 23.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pentru întregi dintr-un interval cunoscut și mic poți sorta fără să compari fiecare pereche de elemente.
    - În exemplu, domeniul este 0–5: numeri aparițiile în șase poziții.
    - Parcurgi frecvențele în ordine crescătoare și adaugi fiecare valoare de atâtea ori cât indică poziția.
    - Dacă o frecvență este zero, bucla interioară nu adaugă nimic.
    - Validează înainte de indexare; contractul de azi respinge întreaga listă dacă găsește o valoare din afara intervalului.

- Dacă n este numărul de elemente și k numărul de valori posibile, timpul este O(n + k): fiecare dintre cele n intrări și cele n rezultate este procesat o dată, în plus vizitezi cele k poziții.
    - Memoria pentru frecvențe este O(k), iar lista rezultată ocupă O(n).
    - Pentru un interval uriaș cu puține date, multe poziții ar fi zero; compară cu selecția din cap. 29.
    - Pentru un interval de la L la R, poți reprezenta valoarea x la indexul x − L: la reconstrucție adaugi L la index.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Datele sunt scoruri mici. În listă apar de două ori 2 și de două ori 5. Reconstrucția reține exact aceste repetiții. Dacă datele sunt goale, lista rezultată e goală, nu plină cu zerouri. True și False sunt valori logice; if valide verifică direct adevărul acelei variabile.

Salvează codul ca [`30_frecvente.py`](https://github.com/nutrina/curs-python/blob/main/lectii/30-sortare-cu-lista-de-frecvente/exemple/30_frecvente.py) (vezi cap. 1).

```python
scoruri = [5, 2, 0, 5, 2]
frecvente = [0] * 6
valide = True
for x in scoruri:
    if 0 <= x and x < len(frecvente):
        frecvente[x] = frecvente[x] + 1
    else:
        valide = False
if valide:
    rezultat = []
    for x in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[x]):
            rezultat.append(x)
    print("Sortata:", rezultat)
else:
    print("Scor in afara intervalului")
```

macOS/Linux: `python3 30_frecvente.py`. Windows: `py -3 30_frecvente.py` (sau `python 30_frecvente.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Sortata: [0, 2, 2, 5, 5]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Desenează frecvențele pentru [3, 0, 3, 1] și prezice ordinea. Control: suma frecvențelor este 4. Indiciu: produsul [0] * 6 inițializează contoarele, nu datele rezultate.
2. Schimbă domeniul la 0–3. Teste: [3, 1] → [1, 3]; [4] → mesaj; [] → []. Indiciu: caută locul unde se stabilește numărul de contoare.
3. Adaptează metoda pentru domeniul de la −2 la 2. Teste: [−2, 2, −1, −2] → [−2, −2, −1, 2]; [−3] → mesaj; [] → []. Indiciu: folosește deplasarea descrisă mai sus și validează înainte de indexare.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Cum știi că rezultatul nu pierde valorile egale? Pentru 3 date într-un interval cu un milion de valori, ce cost al metodei ar conta cel mai mult?

# Lecția 31 — Atelier: verifici și alegi o sortare

**Săptămâna din planificare:** S33



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Testezi rezultatele și explici o alegere pe baza domeniului, dimensiunii și memoriei. Reia selecția (cap. 29) și frecvențele (cap. 30).

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă sortată crescător îndeplinește două condiții: vecinii sunt în ordine nedescrescătoare și rezultatul conține exact aceleași valori cu aceleași repetiții ca sursa.
    - Lungimea singură nu dovedește a doua proprietate.
    - Dacă testezi implementarea ta, poți calcula rezultatul de referință cu sorted din cap. 24, apoi verifica egalitatea.
    - Nu folosi sorted în algoritmul pe care pretinzi că îl testezi.
    - Cazuri utile: listă goală, un singur element, deja sortată, inversă, repetiții, negative și valori extreme.

- Pentru date întregi dintr-un interval mic, frecvențele pot face puține operații față de numărul de comparații al selecției.
    - Când intervalul nu este mic sau sortezi valori cu zecimale, selecția bazată pe comparații poate funcționa fără vector de frecvențe.
    - În practică, Python oferă sorted; în atelier studiezi metodele ca să poți argumenta diferențele.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Exersezi testarea pe selecție. Funcția sortează o copie și o întoarce, iar testele compară cu sortarea de referință. Lista teste conține la rândul ei patru liste; cu for date in teste, fiecare dată de test este o listă întreagă. Contorul numără doar testele identice cu referința.

Salvează codul ca [`31_teste_sortare.py`](https://github.com/nutrina/curs-python/blob/main/lectii/31-atelier-verifici-si-alegi-o-sortare/exemple/31_teste_sortare.py) (vezi cap. 1).

```python
def selectie(date):
    a = date.copy()
    for i in range(0, len(a) - 1):
        ales = i
        for j in range(i + 1, len(a)):
            if a[j] < a[ales]:
                ales = j
        temp = a[i]
        a[i] = a[ales]
        a[ales] = temp
    return a

teste = [[], [3], [3, 2, 1], [4, -2, 4]]
corecte = 0
for date in teste:
    rezultat = selectie(date)
    bun = rezultat == sorted(date)
    print(date, "->", rezultat, bun)
    if bun:
        corecte = corecte + 1
print("Trecute:", corecte)
```

macOS/Linux: `python3 31_teste_sortare.py`. Windows: `py -3 31_teste_sortare.py` (sau `python 31_teste_sortare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
[] -> [] True
[3] -> [3] True
[3, 2, 1] -> [1, 2, 3] True
[4, -2, 4] -> [-2, 4, 4] True
Trecute: 4
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice dacă [1, 1, 2] este o sortare validă a lui [2, 2, 1]; testează manual egalitatea cu referința. Control: lungimile coincid, dar asta nu decide răspunsul. Indiciu: numără repetițiile.
2. Într-o copie greșește intenționat limita interioară ca să ignore ultima poziție. Verifică dacă printre cele patru cazuri apare False; repară și revino la „Trecute: 4”. Indiciu: minimul se poate afla la ultima poziție.
3. Construiește un mic set de teste pentru sortarea prin frecvențe pe 0–5, inclusiv un caz respins. Teste minime: [5, 0, 5] → [0, 5, 5]; [] → []; [6, 0] → mesaj. Indiciu: verifică rezultatele valide prin sorted, dar verifică separat contractul pentru intrările nevalide. Opțional: justifică alegerea dintre metode pentru 1000 de note întregi de la 1 la 10 și pentru cinci altitudini zecimale.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce verifică o referință comparativ cu testul că vecinii sunt în ordine? Care caz din set îți spune dacă ai păstrat repetițiile?

# Lecția 32 — Evaluare: sortare și justificarea alegerii

**Săptămâna din planificare:** S34



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Demonstrezi că alegi, urmărești și testezi o metodă de sortare. Reia cap. 29–31. După antrenament, rezervă circa 30 de minute exercițiilor și notează testele rulate.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- În selecție contează granița dintre partea fixată și zona de căutare.
    - În metoda cu frecvențe contează corespondența între valoare și poziție.
    - Dacă trebuie să depanezi o sortare, verifică întâi dacă pierde valori: verifică dacă fiecare valoare apare de același număr de ori în intrare și în rezultat; apoi verifică ordinea vecinilor.
    - În justificare, precizează ce reprezintă n și k și dacă metoda folosește memorie în plus pentru o listă de rezultate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: funcția de mai jos verifică numai dacă lista este în ordine nedescrescătoare, nu o sortează și nu compară frecvențe. Ea întoarce False imediat ce găsește primul vecin în ordine greșită. Pentru [] bucla nu intră deloc și condiția de ordine este îndeplinită.

Salvează codul ca [`32_ordine.py`](https://github.com/nutrina/curs-python/blob/main/lectii/32-evaluare-sortare-si-justificarea-alegerii/exemple/32_ordine.py) (vezi cap. 1).

```python
def in_ordine(a):
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            return False
    return True

print(in_ordine([0, 2, 2, 5]))
print(in_ordine([2, 1, 4]))
print(in_ordine([]))
```

macOS/Linux: `python3 32_ordine.py`. Windows: `py -3 32_ordine.py` (sau `python 32_ordine.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
True
False
True
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește selecția minimului pe [6, 2, 5, 0] și notează lista după fiecare schimb și poziția fixată. Test de control: după primul schimb, indexul 0 trebuie să conțină 0. Indiciu: caută în toată zona rămasă înainte de schimb.
2. Depanează o reconstrucție care pune fiecare valoare prezentă o singură dată. Modifică numai etapa de reconstrucție și păstrează ordinea crescătoare. Teste: [2, 0, 2] → [0, 2, 2]; [] → []. Indiciu: o frecvență este un număr de repetări, nu doar o condiție de existență.
3. Construiește o sortare pentru coduri întregi de laborator între 10 și 13 inclusiv. Dacă apare un cod nevalid, afișează un mesaj fără listă parțială. Teste: [13, 10, 11, 10] → [10, 10, 11, 13]; [] → []; [10, 14] → mesaj. Argumentează alegerea algoritmului față de cealaltă metodă studiată. Indiciu: domeniul are puține valori, dar nu începe la 0.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți prezenta tabelul urmăririi, codul reparat, programul propriu și rezultatele testelor fără să le confunzi? Scrie o propoziție despre costul metodei pe care ai ales-o.

# Lecția 33 — Consolidare: proiect individual de măsurători

**Săptămâna din planificare:** S35



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești modular un raport de teren: pregătești date din fișier, le organizezi ca listă și sintetizezi valorile. Reia cap. 9, 11, 17 și 24. Folosește exercițiul 2 ca remediere, iar exercițiul 3 ca extensie a proiectului.

**În planificare:** Recapitulare și sistematizare. **Competențele unității:** 6.1, 6.2, 6.3, 6.4, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un proiect mic are etape: precizezi ce linii sunt valide; încarci datele; calculezi din listă; prezinți rezultatele.
    - Pentru formatul de astăzi acceptăm valori întregi de una sau două cifre ASCII pe linie, fără semn, după eliminarea spațiilor.
    - Lista cronologică păstrează observațiile pentru o eventuală verificare, iar la afișare poți folosi o copie sortată.
    - Dintr-o listă goală nu calculezi media, după cum ai văzut în cap. 11.

- Testează câte un modul pe cazuri simple înainte să îl combini cu celelalte.
    - Dacă rezultatul e neașteptat, afișează temporar lista după încărcare: dacă lista e greșită, verifică citirea; dacă lista e bună, verifică sumarul.
    - Nu lăsa afișările de depanare în raportul final dacă ies din contractul convenit.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Citești observații numerice de pe teren. Încărcarea ignoră linia x și nu inversează ordinea. Sumarul calculează media din cele trei valori. Clasamentul separat nu modifică sursa. Rulează cu fișierul de mai jos, apoi cu același fișier înlocuit cu o singură linie „x”; a doua probă ilustrează traseul listei goale.

Salvează în UTF-8 fișierul de date [`teren33.txt`](https://github.com/nutrina/curs-python/blob/main/lectii/33-consolidare-proiect-individual-de-masuratori/exemple/teren33.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
6
x
9
3
```

Salvează codul ca [`33_teren.py`](https://github.com/nutrina/curs-python/blob/main/lectii/33-consolidare-proiect-individual-de-masuratori/exemple/33_teren.py) (vezi cap. 1).

```python
def incarca(nume):
    valori = []
    with open(nume, "r", encoding="utf-8") as f:
        for linie in f:
            text = linie.strip()
            if len(text) <= 2 and text.isascii() and text.isdecimal():
                valori.append(int(text))
    return valori

def afiseaza(valori):
    if len(valori) == 0:
        print("Fara date valide")
    else:
        print("Cronologic:", valori)
        print("Ordonat:", sorted(valori))
        print("Media:", round(sum(valori) / len(valori), 1))

date = incarca("teren33.txt")
afiseaza(date)
```

macOS/Linux: `python3 33_teren.py`. Windows: `py -3 33_teren.py` (sau `python 33_teren.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Cronologic: [6, 9, 3]
Ordonat: [3, 6, 9]
Media: 6.0
```

**Probă 2**

Înainte de această probă, înlocuiește conținutul lui `teren33.txt` cu rândul de mai jos, urmat de Enter, apoi salvează.

```text
x
```

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Fara date valide
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice conținutul listei după fiecare linie din „ 4 ”, „100”, „0”. Control: o valoare are prea multe cifre și nu ajunge în listă. Indiciu: lungimea se măsoară după strip, nu după conversie.
2. Modifică sumarul să arate și numărul observațiilor, dar să afișeze doar mesajul pentru date goale. Teste: fișierul inițial → 3; o singură linie „x” → doar „Fara date valide”. Indiciu: numără lista încărcată, nu liniile fișierului.
3. Extinde proiectul: generează un raport text într-un alt fișier cu numărul de valori din intervalul 0–5 inclusiv și numărul celor peste 5. Teste: 6, x, 9, 3 → contoare 1 și 2; 0 și 5 → 2 și 0; numai x → 0 și 0. Indiciu: adaugă o funcție de numărare separată, apoi o etapă de scriere (cap. 17). Opțional: înlocuiește sorted cu selecția din cap. 29 și compară rezultatele.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Care sunt datele de intrare și ieșirea fiecărei funcții? Ai un test care lovește exact o limită și unul fără date valide?

# Lecția 34 — Consolidare: proiect în echipă și predarea testelor

**Săptămâna din planificare:** S36



## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Integrezi generarea de date, frecvențele, sortarea și funcțiile într-un mini-proiect verificabil. Reia cap. 9, 21, 28 și 30. Poți lucra și singur, jucând pe rând rolurile de constructor și verificator.

**În planificare:** Recapitulare și sistematizare. **Competențele unității:** 6.1, 6.2, 6.3, 6.4, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- În echipă, conveniți înainte de cod asupra contractelor: ce produce generatorul, ce domeniu așteaptă modulul de frecvențe și în ce ordine se afișează rezultatele.
    - Exemplul are două module logice în același fișier: generatorul folosește o regulă recurentă pentru a produce coduri de la 0 la 4; modulul al doilea sortează acele coduri din frecvențe.
    - Numărul valorilor cerute este un întreg n ≥ 0 și poate fi 0.
    - Partea principală are rolul de a chema funcțiile și de a prezenta datele.

- Un coleg scrie modulul de generare, altul proiectează testele pentru sortare folosind și liste date direct.
    - Schimbați rolurile la un test de integrare: comparați rezultatele și verificați că numărul de elemente e păstrat.
    - Nu presupuneți că integrarea funcționează doar fiindcă fiecare modul are un test simplu.
    - Când un test eșuează, notează comanda, intrarea, rezultatul așteptat și cel observat, apoi izolează funcția care primește primele date greșite.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi coduri simulate, nu un fenomen măsurat. Începi cu starea 1; adaugi starea curentă și o actualizezi cu restul lui (2 × stare + 1) la 5. Primele stări sunt 1, 3, 2, 0 și apoi regula se repetă. Sortarea schimbă ordinea, dar nu numărul aparițiilor. Pentru 0 observații, ambele liste afișate sunt goale.

Salvează codul ca [`34_proiect.py`](https://github.com/nutrina/curs-python/blob/main/lectii/34-consolidare-proiect-in-echipa-si-predarea-testelor/exemple/34_proiect.py) (vezi cap. 1).

```python
def genereaza(n):
    stare = 1
    date = []
    for i in range(0, n):
        date.append(stare)
        stare = (2 * stare + 1) % 5
    return date

def ordoneaza_coduri(date):
    frecvente = [0] * 5
    for cod in date:
        frecvente[cod] = frecvente[cod] + 1
    rezultat = []
    for cod in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[cod]):
            rezultat.append(cod)
    return rezultat

date = genereaza(6)
print("Generate:", date)
print("Ordonate:", ordoneaza_coduri(date))
print("Pentru zero:", ordoneaza_coduri(genereaza(0)))
```

macOS/Linux: `python3 34_proiect.py`. Windows: `py -3 34_proiect.py` (sau `python 34_proiect.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Generate: [1, 3, 2, 0, 1, 3]
Ordonate: [0, 1, 1, 2, 3, 3]
Pentru zero: []
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice starea după fiecare dintre primele patru actualizări și distribuția pentru primele patru coduri. Control: n = 1 produce [1] înainte și după sortare. Indiciu: adaugi starea veche înainte de a o schimba.
2. Schimbă formula să folosească restul la 6, fără a lăsa sortarea incompatibilă. Teste: pentru 3 termeni se generează [1, 3, 1], iar sortarea dă [1, 1, 3]; verifică separat sortarea lui [5, 0] → [0, 5]. Indiciu: un test cu date generate nu atinge neapărat toate codurile posibile.
3. Predați o versiune care compară distribuțiile din două rulări cu număr diferit de termeni. Afișați pentru fiecare cod numărul aparițiilor din prima și a doua rulare. Teste pentru regula inițială: pentru n = 0 și n = 1, codul 1 are perechea de frecvențe (0, 1), orice alt cod are (0, 0); pentru n = 4 și n = 4, perechile sunt toate formate din valori egale. Indiciu: extrageți numărarea într-o funcție care întoarce lista de frecvențe. Opțional: exportați raportul sau descrieți un buton care l-ar afișa.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aveți un test pe generator, un test cu date directe pentru sortare și un test de integrare? Explicați ce ați repara mai întâi dacă totalul codurilor generate ar fi mai mic decât n.
