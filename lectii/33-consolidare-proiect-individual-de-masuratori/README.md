# Lecția 33 — Consolidare: proiect individual de măsurători

**Săptămâna din planificare:** S35

[← Lecția 32](../32-evaluare-sortare-si-justificarea-alegerii/README.md) · [Cuprins](../../README.md) · [Lecția 34 →](../34-consolidare-proiect-in-echipa-si-predarea-testelor/README.md)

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

Salvează în UTF-8 fișierul de date [`teren33.txt`](exemple/teren33.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
6
x
9
3
```

Salvează codul ca [`33_teren.py`](exemple/33_teren.py) (vezi cap. 1).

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

---

[← Lecția 32](../32-evaluare-sortare-si-justificarea-alegerii/README.md) · [Cuprins](../../README.md) · [Lecția 34 →](../34-consolidare-proiect-in-echipa-si-predarea-testelor/README.md)
