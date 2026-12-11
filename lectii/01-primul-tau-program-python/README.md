# Lecția 01 — Primul tău program Python

**Săptămâna din planificare:** S1

[Cuprins](../../README.md) · [Lecția 02 →](../02-citire-decizii-si-reprezentari/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un program îi spune calculatorului ce pași să urmeze. Vei scrie unul pentru totalul caietelor tale. În [De ce Python?](../../ghid/de-ce-python/README.md) ai văzut de ce merită să lași calculatorul să repete calcule.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Înainte să începi

Urmează [Pregătirea mediului](../../ghid/pregatire-mediu/README.md) înainte de oră.

În **editor** scrii și salvezi text simplu. În **terminal** tastezi comenzi ca să rulezi programul.

Pașii care duc la rezultat formează un **algoritm**. Azi aduni două cantități și anunți totalul.

### Sintaxa de bază

**Sintaxa** înseamnă regulile de scriere a codului. O **instrucțiune** cere un pas. Azi Python le urmează de sus în jos.

- `print()` este o funcție care afișează. Parantezele marchează **apelul**, adică cererea de a executa funcția. În `print("Salut")`, ghilimelele drepte delimitează textul afișat.
- Un **comentariu** este o notă pe care Python o ignoră: `# primul meu mesaj`.

**Indentarea** înseamnă retragerea liniei prin spații la început. Azi scrii de la marginea stângă. În lecția 02 vei grupa linii prin retragere.

### Variabila: un nume pentru o valoare

O **variabilă** este un nume prin care regăsești o valoare, ca eticheta unui borcan.

1. În `caiete = 3`, semnul `=` face o **atribuire**: leagă numele din stânga de valoarea din dreapta.
2. În `caiete = caiete + 2`, `+` adună mai întâi `2` la valoarea veche. Numele primește valoarea `5`.
3. În `print("Total:", caiete)`, virgula desparte cele două lucruri de afișat. Pe ecran între ele apare un spațiu.

Începe numele cu o literă și nu lăsa spații. Python vede `caiete` și `Caiete` ca nume diferite.

### Dacă o linie nu merge

- `SyntaxError`: o regulă de scriere nu e respectată. Caută o ghilimea sau o paranteză lipsă.
- `NameError`: Python nu recunoaște numele. Compară-l cu numele din atribuire.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

După a treia linie, `total` este `5`. `initiale` și `primite` rămân `3` și `2`.

Copiază numai codul de mai jos în editor. Salvează-l ca [`01_caiete.py`](exemple/01_caiete.py) în folderul de lucru. Finalul `.py` arată că fișierul conține cod Python.

Deschide terminalul în acel folder, ca în ghid. Tastează acolo comanda de sub cod. Salvează din nou după orice schimbare.

```python
initiale = 3
primite = 2
total = initiale + primite
print("Total:", total)
```

- **macOS/Linux:** `python3 01_caiete.py`
- **Windows:** `py -3 01_caiete.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 01_caiete.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Total: 5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește valorile

Prezice valorile celor trei variabile după linia 3 dacă ai `8` caiete și mai primești `4`.

- **Control:** Rulează cu aceste date. Cu a doua valoare `0`, totalul trebuie să fie `8`.
- **Indiciu:** Atribuirea către `total` nu rescrie celelalte valori.

### 2. Repară un nume

Salvează o copie. Schimbă numai `total` din apelul `print()` în `Total`. Rulează și repară eroarea.

- **Test:** Cu `3` și `2`, trebuie să reapară `Total: 5`.
- **Indiciu:** Compară numele literă cu literă.

### 3. Calculează paginile citite

Scrie un fișier nou pentru totalul paginilor citite dimineața și seara. Scrie cele două cantități în cod.

- **Teste:** `12` și `8` → `Pagini: 20`; `0` și `7` → `Pagini: 7`.
- **Indiciu:** Alege câte un nume pentru fiecare cantitate și unul pentru total.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți arăta unde scrii codul, unde tastezi comanda și unde citești rezultatul? Dacă le confunzi, refă pașii din exemplu cu fișierul original.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2001%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2001%20%E2%80%94%20Primul%20t%C4%83u%20program%20Python%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F01-primul-tau-program-python%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Primii pași în Python — Real Python](https://realpython.com/python-first-steps/): vezi alte calcule și atribuiri.
- [Cursul gratuit Python for Everybody](https://www.py4e.com/): aprofundează pașii de la o idee la un program.

De la idee la program: stabilești datele și rezultatul dorit, apoi alegi algoritmul. Scrii pașii în Python, verifici rezultatul și repari cauza dacă nu se potrivește.

Găsești alte materiale și un glosar în [Resurse suplimentare](../../ghid/resurse/README.md).

---

[Cuprins](../../README.md) · [Lecția 02 →](../02-citire-decizii-si-reprezentari/README.md)
