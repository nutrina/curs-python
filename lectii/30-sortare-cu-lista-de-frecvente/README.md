# Lecția 30 — Sortare cu listă de frecvențe

**Săptămâna din planificare:** S32

[← Lecția 29](../29-sortare-prin-selectia-minimului/README.md) · [Cuprins](../../README.md) · [Lecția 31 →](../31-atelier-verifici-si-alegi-o-sortare/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 29 ai sortat comparând valorile.
Acum vei sorta numărând de câte ori apare fiecare valoare.
Merită să încerci metoda când ai multe scoruri întregi, dar puține scoruri posibile.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Un contor pentru fiecare scor

Imaginează-ți o cutie pentru fiecare scor, etichetată de la `0` la `5`.
Pentru fiecare scor primit, pui un jeton în cutia potrivită.

- O **frecvență** este numărul de apariții al unei valori, ca în lecția 21.
- `[0] * 6` pregătește șase contoare cu valoarea `0`. Poziția fiecărui contor este chiar scorul.
- Dacă `scor` este `2`, crești `frecvente[2]` cu `1`.

### Verifică scorul înainte să atingi contorul

- `valide` este un semnal cu două valori: `True` înseamnă „încă totul e în regulă”, iar `False` înseamnă „am găsit o eroare”.
- Pornește cu `True`. La un întreg din afara intervalului, schimbă semnalul în `False` și nu accesa lista pentru acel scor.
- De exemplu, pentru `-1`, nu folosi `frecvente[-1]`. Ar fi ultima poziție, nu o cutie pentru `-1`.
- La final, `if valide:` permite afișarea listei numai dacă toate scorurile au fost acceptate.

### Citește cutiile de la mic la mare

Acesta este pasul nou: refaci lista din contoare. Metoda se numește **sortare prin numărare**.

- Bucla cu `x` trece prin scorurile posibile, în ordine.
- Bucla cu `repetitie` adaugă scorul `x` de `frecvente[x]` ori.
- Dacă `frecvente[2]` este `2`, adaugi `2` de două ori. Dacă este `0`, nu adaugi nimic.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Datele conțin câte două apariții ale lui `2` și `5`. Verifică dacă rezultatul le păstrează pe toate.
Cu `scoruri = []`, niciun contor nu crește. Programul afișează o listă goală, nu șase zerouri.

Salvează codul în fișierul text [`30_frecvente.py`](exemple/30_frecvente.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
scoruri = [5, 2, 0, 5, 2]
frecvente = [0] * 6
valide = True
for scor in scoruri:
    if 0 <= scor and scor < len(frecvente):
        frecvente[scor] = frecvente[scor] + 1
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

<!-- sandbox -->

macOS/Linux: `python3 30_frecvente.py`. Windows: `py -3 30_frecvente.py`.
Dacă în ghid ai folosit `python`, rulează `python 30_frecvente.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Sortata: [0, 2, 2, 5, 5]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează frecvențele și prezice lista sortată.
   - **Teste:** `[3, 0, 3, 1]`.
   - **Control:** Suma contoarelor este `4`.
   - **Indiciu:** Contoarele nu sunt lista rezultat.

2. Schimbă intervalul acceptat: de la `0` la `3` inclusiv.
   - **Teste:** `[3, 1]` → `[1, 3]`; `[4]` → mesaj; `[]` → `[]`.
   - **Control:** În cazul respins, nu afișa o listă parțială.
   - **Indiciu:** Caută unde se stabilește numărul de contoare.

3. Compară pe hârtie sortarea prin numărare cu selecția din lecția 29.
   - **Teste:** `[0, 1, 1]` între `0` și `5`; `[0, 1, 1000000]` între `0` și `1000000`.
   - **Control:** Explică în care caz ai aloca multe contoare nefolosite.
   - **Indiciu:** Numără scorurile posibile, nu doar pe cele primite.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- De ce lista sortată păstrează toate repetițiile?
- De ce verifici scorul înainte să accesezi contorul?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2030%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2030%20%E2%80%94%20Sortare%20cu%20list%C4%83%20de%20frecven%C8%9Be%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F30-sortare-cu-lista-de-frecvente%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Sortarea din Python (documentația Python, în engleză)](https://docs.python.org/3/howto/sorting.html) — folosește `sorted()` ca reper, nu în algoritmul propriu.
- [Sortarea unei liste (Real Python, în engleză)](https://realpython.com/python-sort/) — vezi cum obții o listă ordonată fără să modifici sursa.
- Pentru `n` scoruri și `k` scoruri posibile, costul în timp se notează `O(n + k)`. Treci prin intrare, vizitezi cele `k` contoare și adaugi `n` rezultate. Contoarele ocupă `k` poziții.

**Extensie: intervalul nu începe la zero.** Pentru intervalul de la `L` la `R`, contorul valorii `x` este la poziția `x - L`. La refacere, adaugi `L` la poziție.

- **Teste:** Pentru intervalul `-2` până la `2`: `[-2, 2, -1, -2]` → `[-2, -2, -1, 2]`; `[-3]` → mesaj; `[]` → `[]`.
- **Control:** Validează înainte de indexare și nu afișa rezultat parțial.
- **Indiciu:** Pentru `L = -2`, contorul lui `-2` trebuie să fie la poziția `0`.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 29](../29-sortare-prin-selectia-minimului/README.md) · [Cuprins](../../README.md) · [Lecția 31 →](../31-atelier-verifici-si-alegi-o-sortare/README.md)
