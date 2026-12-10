# Lecția 24 — Copii, ordine și metode noi

**Săptămâna din planificare:** S25

[← Lecția 23](../23-metode-cauti-inserezi-si-stergi/README.md) · [Cuprins](../../README.md) · [Lecția 25 →](../25-atelier-curatarea-unei-liste-de-observatii/README.md)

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

Salvează codul ca [`24_copie.py`](exemple/24_copie.py) (vezi cap. 1).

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

---

[← Lecția 23](../23-metode-cauti-inserezi-si-stergi/README.md) · [Cuprins](../../README.md) · [Lecția 25 →](../25-atelier-curatarea-unei-liste-de-observatii/README.md)
