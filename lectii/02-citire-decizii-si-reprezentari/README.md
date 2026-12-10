# Lecția 02 — Citire, decizii și reprezentări

**Săptămâna din planificare:** S2

[← Lecția 01](../01-primul-tau-program-python/README.md) · [Cuprins](../../README.md) · [Lecția 03 →](../03-repetitii-module-si-costul-unui-algoritm/README.md)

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

Salvează codul ca [`02_prag.py`](exemple/02_prag.py) (vezi cap. 1).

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

---

[← Lecția 01](../01-primul-tau-program-python/README.md) · [Cuprins](../../README.md) · [Lecția 03 →](../03-repetitii-module-si-costul-unui-algoritm/README.md)
