# Lecția 26 — Generare prin filtrarea candidaților

**Săptămâna din planificare:** S27

[← Lecția 25](../25-atelier-curatarea-unei-liste-de-observatii/README.md) · [Cuprins](../../README.md) · [Lecția 27 →](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 25 ai ales valori dintr-o listă deja scrisă.
Acum încerci pe rând valori posibile și construiești singur lista.
Poți astfel să găsești toate punctele de control de pe o riglă, fără să omiți vreunul.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Încearcă fiecare candidat

Un candidat este o valoare pe care urmează să o verifici. Imaginează-ți că treci cu degetul peste gradațiile unei rigle.

- `range(1, limita + 1)` începe la `1` și ajunge până la `limita` inclusiv.
- `x % 4 == 0` testează dacă `x` se împarte exact la `4`.
- `x % 3 != 0` testează dacă `x` nu se împarte exact la `3`.
- Le legi cu `and`: de exemplu, accepți `8`, dar respingi `12`.

### Încearcă doar multiplii lui `4`

Poți sări direct între marcajele din 4 în 4 cm. Pasul este distanța dintre valorile pe care le încerci.

- `range(4, 13, 4)` produce `4`, `8` și `12`, fără să includă `13`.
- Mai ai de testat doar împărțirea la `3`. Lista finală rămâne aceeași ca atunci când încerci toate valorile.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pe o riglă de 20 cm vrei marcajele din 4 în 4 cm. Le omiți pe cele care coincid cu marcajele din 3 în 3 cm.
La `12` al doilea test este fals. Prin urmare, `marcaje` rămâne neschimbată la acel pas.

Salvează codul în fișierul text [`26_marcaje.py`](exemple/26_marcaje.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
limita = 20
marcaje = []
for x in range(1, limita + 1):
    if x % 4 == 0 and x % 3 != 0:
        marcaje.append(x)
print("Marcaje:", marcaje)
```

<!-- sandbox -->

macOS/Linux: `python3 26_marcaje.py`. Windows: `py -3 26_marcaje.py`.
Dacă în ghid ai folosit `python`, rulează `python 26_marcaje.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Marcaje: [4, 8, 16, 20]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează multiplii pozitivi ai lui `4` până la `13`. Marchează-i pe cei acceptați.
   - **Teste:** Limita este `13`.
   - **Control:** `12` nu apare în lista finală.
   - **Indiciu:** Verifică separat cele două resturi.

2. Schimbă bucla să viziteze doar multiplii lui `4`. Elimină testul care nu mai este necesar.
   - **Teste:** `20` → `[4, 8, 16, 20]`; `3` → `[]`.
   - **Control:** Nu pierde marcajul de la limită.
   - **Indiciu:** Pornește de la primul multiplu pozitiv.

3. Construiește lista numerelor pozitive până la limită, cu ultima cifră `5`, care sunt multipli de `5`.
   - **Teste:** `29` → `[5, 15, 25]`; `4` → `[]`; `5` → `[5]`.
   - **Control:** Nicio valoare nu depășește limita.
   - **Indiciu:** Reia calculul ultimei cifre din lecția 4.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- De ce scrii `limita + 1` dacă și ultima valoare ar putea fi acceptată?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Funcția `range()` (documentația Python, în engleză)](https://docs.python.org/3/tutorial/controlflow.html#the-range-function) — vezi cum alegi pasul.
- [Intervale numerice (Real Python, în engleză)](https://realpython.com/python-range/) — compară exemplele cu și fără pas explicit.
- Dacă dublezi o limită mare, ambele bucle încearcă aproximativ de două ori mai mulți candidați. Spui că au cost liniar în raport cu limita.
- Caută un pas care generează direct valorile din ultimul exercițiu.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 25](../25-atelier-curatarea-unei-liste-de-observatii/README.md) · [Cuprins](../../README.md) · [Lecția 27 →](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md)
