# Lecția 27 — Generare dintr-o formulă: poziții la cădere

**Săptămâna din planificare:** S28

[← Lecția 26](../26-generare-prin-filtrarea-candidatilor/README.md) · [Cuprins](../../README.md) · [Lecția 28 →](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 26 ai verificat candidați și ai păstrat doar o parte.
Acum calculezi direct valoarea de la fiecare poziție, folosind aceeași formulă.
Poți astfel estima distanțele pe care le parcurge un obiect în cădere la momente alese de tine.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Un număr pentru fiecare poziție

Aici, un **șir** este o secvență ordonată de numere, nu un text precum `"apa"`.
Un termen este o valoare din secvență. Indicele ei este numărul poziției, începând de la `0`.

Imaginează-ți un dulap cu sertare numerotate. Poți deschide direct sertarul `3`, fără să deschizi sertarele dinainte.
La fel, formula folosește doar indicele ca să calculeze termenul cerut.

### De la poziție la secunde și metri

- Alegi un moment la fiecare jumătate de secundă. `i * 0.5` dă timpul, în secunde, pentru indicele `i`.
- Exemplu: pentru `i = 2`, ai `1.0` secunde.
- În model, obiectul pleacă de la repaus și neglijezi rezistența aerului. Distanța în metri este `0.5 * g * t ** 2`.
- `t ** 2` înseamnă `t * t`.
- `t` este timpul, iar `g` este accelerația gravitațională, aproximată la `9.8` metri pe secundă la pătrat.
- `range(0, 5)` include momentul inițial. Produce cinci indici, de la `0` la `4`.
- `round(distanta(timp), 1)` rotunjește distanța la o zecimală pentru lista afișată.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru `i = 3`, funcția primește `1.5` secunde. Formula dă `11.025` metri înainte de rotunjire.
În listă vezi `11.0`. Acestea sunt valori calculate, nu măsurători efective.

Salvează codul în fișierul text [`27_cadere.py`](exemple/27_cadere.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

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

<!-- sandbox -->

macOS/Linux: `python3 27_cadere.py`. Windows: `py -3 27_cadere.py`.
Dacă în ghid ai folosit `python`, rulează `python 27_cadere.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Metri: [0.0, 1.2, 4.9, 11.0, 19.6]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează momentele generate dacă folosești `range(0, 3)`.
   - **Teste:** Începi de la indicele `0`.
   - **Control:** Prima distanță este `0.0` metri.
   - **Indiciu:** Nu incluzi indicele de oprire.

2. Schimbă pasul de timp la o secundă și generează trei observații de la repaus.
   - **Teste:** Așteaptă `[0.0, 4.9, 19.6]`.
   - **Control:** Primul moment este `0`, iar ultimul este `2`.
   - **Indiciu:** Schimbă numărul de indici și calculul timpului.

3. Generează ariile pătratelor cu laturi întregi de la `1` la `n` centimetri.
   - **Teste:** `n = 4` → `[1, 4, 9, 16]`; `n = 0` → `[]`.
   - **Control:** Afișează unitatea: centimetri pătrați.
   - **Indiciu:** Folosește o funcție care calculează aria direct din latură.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Poți calcula distanța pentru `t = 10` fără să generezi observațiile anterioare? Explică de ce.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Funcția `range()` (documentația Python, în engleză)](https://docs.python.org/3/library/stdtypes.html#range) — consultă regulile pentru început, oprire și pas.
- [Intervale numerice (Real Python, în engleză)](https://realpython.com/python-range/) — urmărește ce valori primești când alegi începutul și oprirea.
- Dacă folosești datele pentru alte calcule, păstrează distanțele nerotunjite. Rotunjește doar când le afișezi.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 26](../26-generare-prin-filtrarea-candidatilor/README.md) · [Cuprins](../../README.md) · [Lecția 28 →](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md)
