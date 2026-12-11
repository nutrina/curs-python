# Lecția 28 — Generare recurentă: fiecare pas depinde de trecut

**Săptămâna din planificare:** S30

[← Lecția 27](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md) · [Cuprins](../../README.md) · [Lecția 29 →](../29-sortare-prin-selectia-minimului/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 27 ai calculat fiecare termen direct, din indice.
Acum calculezi fiecare valoare nouă din valorile anterioare.
Așa poți simula, de exemplu, evoluția unei populații pe mai multe zile.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Pornește de la valori cunoscute

O **recurență** este o regulă care folosește termeni anteriori ca să-l calculeze pe următorul.
În secvența Fibonacci de azi, primele două valori sunt `0` și `1`. Apoi aduni ultimele două.

- La început, `a = 0` și `b = 1`. Salvezi întâi termenul `a` în listă.
- `urmator = a + b` calculează suma vechilor valori.
- Mută apoi `b` în `a`, iar suma salvată în `b`.

### Păstrează suma înainte de mutare

Imaginează-ți două pahare marcate `a` și `b`. Măsori totalul într-un al treilea pahar înainte să muți conținutul lui `b` în `a`.
Al treilea pahar joacă rolul lui `urmator`: păstrează suma când valorile vechi încep să se schimbe.

- După primul pas, perechea `(a, b)` trece din `(0, 1)` în `(1, 1)`.
- `len(termeni) < n` ține bucla pornită până când lista are `n` termeni.
- Pentru `n = 0`, nu intri în buclă. Pentru `n = 1`, lista conține doar `[0]`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Programul generează șapte termeni. Urmărește `a` și `b` după fiecare trecere prin buclă.
După a doua trecere, `(a, b)` este `(1, 2)`. Lista conține atunci `[0, 1]`.

Salvează codul în fișierul text [`28_recurenta.py`](exemple/28_recurenta.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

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

<!-- sandbox -->

macOS/Linux: `python3 28_recurenta.py`. Windows: `py -3 28_recurenta.py`.
Dacă în ghid ai folosit `python`, rulează `python 28_recurenta.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Termeni: [0, 1, 1, 2, 3, 5, 8]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează perechea `(a, b)` înainte și după fiecare dintre primele patru treceri.
   - **Teste:** Pornește de la `(0, 1)`.
   - **Control:** Pentru `n = 1`, lista conține numai `[0]`.
   - **Indiciu:** Adaugi `a` înainte să schimbi perechea.

2. Într-o copie, înlocuiește cele trei linii de la `urmator = a + b` la `b = urmator`.
   - **Teste:** Încearcă `a = b`, apoi `b = a + b`; rulează cu `n = 3`.
   - **Control:** După reparație trebuie să obții `[0, 1, 1]`.
   - **Indiciu:** Verifică dacă suma folosește valoarea veche a lui `a`.

3. Simulează o populație pentru `n` zile, inclusiv ziua `0`. Începe cu `3`, apoi dublează valoarea și scade `1` zilnic.
   - **Teste:** `n = 4` → `[3, 5, 9, 17]`; `n = 0` → `[]`.
   - **Control:** Generează exact `n` valori.
   - **Indiciu:** Ai nevoie doar de ultima valoare.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Ce valori trebuie să păstrezi ca să calculezi următorul termen?
- Cum diferă această regulă de formula din lecția 27?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Bucle și secvența Fibonacci (documentația Python, în engleză)](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming) — compară scrierea din documentație cu actualizarea în trei linii.
- [Bucle `while` (Real Python, în engleză)](https://realpython.com/python-while-loop/) — vezi când se oprește o buclă cu condiție.
- Dacă doar afișezi termenii pe rând, nu ai nevoie de lista completă. Valorile întregi ale termenilor mari au totuși nevoie de mai mult loc în memorie.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 27](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md) · [Cuprins](../../README.md) · [Lecția 29 →](../29-sortare-prin-selectia-minimului/README.md)
