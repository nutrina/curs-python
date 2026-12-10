# Lecția 30 — Sortare cu listă de frecvențe

**Săptămâna din planificare:** S32

[← Lecția 29](../29-sortare-prin-selectia-minimului/README.md) · [Cuprins](../../README.md) · [Lecția 31 →](../31-atelier-verifici-si-alegi-o-sortare/README.md)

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

Salvează codul ca [`30_frecvente.py`](exemple/30_frecvente.py) (vezi cap. 1).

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

---

[← Lecția 29](../29-sortare-prin-selectia-minimului/README.md) · [Cuprins](../../README.md) · [Lecția 31 →](../31-atelier-verifici-si-alegi-o-sortare/README.md)
