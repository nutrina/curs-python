# Lecția 31 — Atelier: verifici și alegi o sortare

**Săptămâna din planificare:** S33

[← Lecția 30](../30-sortare-cu-lista-de-frecvente/README.md) · [Cuprins](../../README.md) · [Lecția 32 →](../32-evaluare-sortare-si-justificarea-alegerii/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai sortat prin selecție în lecția 29 și prin numărare în lecția 30.
Acum verifici dacă rezultatele sunt corecte, chiar când ai repetiții.
Așa poți prinde o eroare înainte să folosești lista într-un raport de măsurători.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Verifică ordinea și aparițiile

Imaginează-ți un rând ordonat de elevi. Nu e suficient să fie în ordine: trebuie să fie aceiași elevi.
La fel, o sortare nu schimbă valorile sau numărul aparițiilor acestora.

- `[1, 1, 2]` este în ordine, dar nu este o sortare corectă pentru `[1, 2, 2]`.
- `sorted(date)` oferă răspunsul de referință, adică reperul cu care compari rezultatul.
- Nu apela `sorted(date)` în funcția testată. Altfel testezi funcția Python, nu algoritmul tău.

### Grupează cazurile fără să le amesteci

O listă poate avea alte liste ca elemente. E ca un dosar în care fiecare fișă conține propriul test.

- În `teste = [[], [3]]` ai două cazuri: lista goală și lista cu un singur număr.
- În `for date in teste:`, `date` este o listă întreagă la fiecare pas.

### Compară pe date pe care le acceptă ambele metode

- Selecția compară numere. Nu are nevoie de o listă de frecvențe.
- În exemplu, `prin_numarare(date)` cere doar întregi între `0` și `5`. Funcția presupune că ai verificat deja intrarea.
- Folosește `[5, 0, 5]` ca probă comună. `sorted(date)` dă `[0, 5, 5]`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Mai întâi rulezi patru teste pe funcția `selectie(date)`, care ordonează o copie.
Apoi compari ambele funcții pe același caz valid. Verificarea intrărilor respinse rămâne în programul din lecția 30.

Salvează codul în fișierul text [`31_teste_sortare.py`](exemple/31_teste_sortare.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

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

def prin_numarare(date):
    frecvente = [0] * 6
    for cod in date:
        frecvente[cod] = frecvente[cod] + 1
    rezultat = []
    for cod in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[cod]):
            rezultat.append(cod)
    return rezultat

date = [5, 0, 5]
referinta = sorted(date)
print("Ambele, pe", date)
print("Selectie:", selectie(date) == referinta)
print("Numarare:", prin_numarare(date) == referinta)
```

<!-- sandbox -->

macOS/Linux: `python3 31_teste_sortare.py`. Windows: `py -3 31_teste_sortare.py`.
Dacă în ghid ai folosit `python`, rulează `python 31_teste_sortare.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
[] -> [] True
[3] -> [3] True
[3, 2, 1] -> [1, 2, 3] True
[4, -2, 4] -> [-2, 4, 4] True
Trecute: 4
Ambele, pe [5, 0, 5]
Selectie: True
Numarare: True
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Verifică pe hârtie dacă rezultatul este o sortare corectă pentru lista dată.
   - **Teste:** Sursa `[2, 2, 1]`; rezultatul propus `[1, 1, 2]`.
   - **Control:** Lungimile coincid. Verifică și aparițiile.
   - **Indiciu:** Numără de câte ori apare `2` în fiecare listă.

2. Într-o copie, schimbă limita buclei cu `j` ca să ignore ultima poziție. Rulează, apoi repară.
   - **Teste:** Încearcă mai ales `[3, 2, 1]`.
   - **Control:** Caută `False`, apoi revino la `Trecute: 4`.
   - **Indiciu:** Minimul se poate afla la ultima poziție.

3. Într-o copie a programului din lecția 30, verifică ce se întâmplă cu valori respinse și cu date valide.
   - **Teste:** `[5, 0, 5]` → `[0, 5, 5]`; `[]` → `[]`; `[6, 0]` → mesaj.
   - **Control:** Notează ce ai obținut pentru fiecare test.
   - **Indiciu:** Compară cu `sorted()` doar în cazurile valide.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Care test verifică dacă păstrezi repetițiile?
- De ce nu este suficient să verifici dacă vecinii sunt în ordine?
- Dintre cele două metode, pe care o poți folosi direct pentru distanțe cu zecimale?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Sortarea din Python (documentația Python, în engleză)](https://docs.python.org/3/howto/sorting.html) — află ce alte tipuri de date poți ordona.
- [Sortarea unei liste (Real Python, în engleză)](https://realpython.com/python-sort/) — vezi exemple cu numere și texte.
- Care metodă studiată se potrivește pentru o mie de note întregi de la `1` la `10`?

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 30](../30-sortare-cu-lista-de-frecvente/README.md) · [Cuprins](../../README.md) · [Lecția 32 →](../32-evaluare-sortare-si-justificarea-alegerii/README.md)
