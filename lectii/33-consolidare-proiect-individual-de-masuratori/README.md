# Lecția 33 — Consolidare: proiect individual de măsurători

**Săptămâna din planificare:** S35

[← Lecția 32](../32-evaluare-sortare-si-justificarea-alegerii/README.md) · [Cuprins](../../README.md) · [Lecția 34 →](../34-consolidare-proiect-in-echipa-si-predarea-testelor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 32 ai notat ce obții din fiecare test de sortare.
Acum vei folosi teste pentru a verifica un raport pornind de la măsurători dintr-un fișier.
Raportul îți arată media și ordinea valorilor fără să schimbe notițele de teren.

**În planificare:** Recapitulare și sistematizare. **Competențele unității:** 6.1, 6.2, 6.3, 6.4, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Citește și acceptă numai rândurile potrivite

Imaginează-ți că transcrii notițele de teren și lași deoparte rândurile ilizibile. Nu schimbi notițele originale.

- `linie.strip()` înlătură spațiile și sfârșitul de rând de la margini.
- După curățare, accepți o cifră sau două dintre `0` și `9`, fără semn.
- `text.isascii()` și `text.isdecimal()` verifică împreună că ai numai cifrele obișnuite de la `0` la `9`.
- De exemplu, `" 4 "` devine `"4"` și trece. `"100"` și `"x"` sunt respinse.

### Fă câte o treabă pe rând

Gândește-te la două fișe de lucru: una strânge valorile, cealaltă calculează media. Programul principal afișează rezultatele.

- `incarca(nume)` citește fișierul și întoarce valorile acceptate, în ordinea citirii.
- `media(valori)` calculează și întoarce un număr. O apelezi doar dacă lista nu e goală (lecția 11).
- `sorted(date)` dă o listă ordonată fără să schimbe notițele citite (lecția 24).
- Dacă raportul nu arată cum te aștepți, verifică întâi lista citită. Dacă e corectă, verifică media.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Funcția `incarca(nume)` ignoră rândul `x`. Calculezi media doar din cele trei valori acceptate.
A doua probă folosește un fișier cu un singur rând nevalid. Verifică mesajul în locul mediei.

Salvează în UTF-8 fișierul de date [`teren33.txt`](exemple/teren33.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
6
x
9
3
```

Salvează codul în fișierul text [`33_teren.py`](exemple/33_teren.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
def incarca(nume):
    valori = []
    with open(nume, "r", encoding="utf-8") as f:
        for linie in f:
            text = linie.strip()
            if len(text) <= 2 and text.isascii() and text.isdecimal():
                valori.append(int(text))
    return valori

def media(valori):
    return round(sum(valori) / len(valori), 1)

date = incarca("teren33.txt")
if len(date) == 0:
    print("Fara date valide")
else:
    print("Cronologic:", date)
    print("Ordonat:", sorted(date))
    print("Media:", media(date))
```

macOS/Linux: `python3 33_teren.py`. Windows: `py -3 33_teren.py`.
Dacă în ghid ai folosit `python`, rulează `python 33_teren.py`.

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

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Prezice lista după fiecare rând, apoi rulează cu aceste date.
   - **Teste:** Scrie rândurile ` 4 `, `100`, `0`, în această ordine.
   - **Control:** În raport apar două valori acceptate.
   - **Indiciu:** Lungimea se verifică după `strip()`.

2. Afișează și numărul observațiilor dacă lista nu e goală.
   - **Teste:** Fișierul inițial → `3`; doar `x` → `Fara date valide`.
   - **Control:** Când nu ai date valide, afișează doar mesajul.
   - **Indiciu:** Numără valorile încărcate, nu rândurile fișierului.

3. Pleacă din nou de la exemplu. Adaugă două contoare: pentru valorile din `0`–`5` și pentru cele peste `5`.
   - **Teste:** `6, x, 9, 3` → `1` și `2`; `0, 5` → `2` și `0`; `x` → `0` și `0`. Scrie fiecare valoare pe rând separat.
   - **Control:** Include `5` în primul contor. Afișează ambele contoare chiar și când lista e goală.
   - **Indiciu:** Calculează într-o funcție separată și afișează în programul principal.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Ce primește și ce întoarce fiecare funcție?
- Ai rulat un caz la limită și unul fără date valide?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2033%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2033%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20de%20m%C4%83sur%C4%83tori%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F33-consolidare-proiect-individual-de-masuratori%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Primele lecții de Python pentru analiza datelor (Software Carpentry, în engleză)](https://swcarpentry.github.io/python-novice-inflammation/) — vezi cum se încarcă și se rezumă date experimentale.
- [Primii pași cu NumPy (documentația NumPy, în engleză)](https://numpy.org/doc/stable/user/absolute_beginners.html) — vezi cum poți calcula pe mai multe măsurători.
- [Un tur al bibliotecii NumPy (Real Python, în engleză)](https://realpython.com/numpy-tutorial/) — explorează câteva moduri de a lucra cu date numerice.
- [Google Colab (în engleză)](https://colab.research.google.com/) — un caiet Python online, bun pentru proiecte cu date, NumPy, pandas și grafice. Cere un cont Google; folosește contul școlii, dacă ai unul.
- Scrie contoarele într-un fișier nou, de exemplu `raport33.txt`, folosind lecția 17. Sau compară `sorted(date)` cu selecția din lecția 29.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 32](../32-evaluare-sortare-si-justificarea-alegerii/README.md) · [Cuprins](../../README.md) · [Lecția 34 →](../34-consolidare-proiect-in-echipa-si-predarea-testelor/README.md)
