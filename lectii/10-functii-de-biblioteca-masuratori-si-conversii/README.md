# Lecția 10 — Funcții de bibliotecă: măsurători și conversii

**Săptămâna din planificare:** S11

[← Lecția 09](../09-functii-din-pasi-in-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 11 →](../11-colectii-si-evaluare-subprograme/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 09 ai scris o funcție proprie. Acum alegi funcții gata făcute ca să convertești măsurători, să calculezi distanțe și să rotunjești rezultate. Nu trebuie să rescrii operațiile matematice de fiecare dată.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Transformi textul și formezi o etichetă

- `float("2.5")` transformă textul într-un număr cu zecimale. În cod și în acest text numeric, scrie punct, nu virgulă. `int()` din lecția 02 lucrează cu întregi.
- `str(7)` face textul `"7"`. `"Proba " + str(7)` lipește cele două texte. Lipirea se numește **concatenare** și nu adaugă spații de la sine.

### Calculezi o distanță

`abs()` dă distanța față de `0` pe axa numerelor. Ca la o riglă pornită din mijloc, te interesează câți centimetri te-ai îndepărtat, nu direcția. `abs(-2.5)` dă `2.5`.

- Un **modul** grupează cod refolosibil. E ca un sertar din biblioteca Python, unde găsești unelte pentru același tip de problemă.
- `import math` îți deschide accesul la modulul `math`. În `math.sqrt(9)`, punctul ia funcția `sqrt` din acel modul. Rezultatul este `3.0`.
- `math.sqrt()` calculează rădăcina pătrată a unui număr nenegativ. `3` este rădăcina lui `9`, fiindcă `3 * 3` dă `9`.

### Rotunjești la final

`round(1.414, 2)` dă `1.41`. Al doilea argument cere câte zecimale să păstrezi la rotunjire. Afișarea nu completează automat zerourile de la final: poți vedea `6.5`, nu `6.50`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un punct se deplasează cu `-2.5` cm pe orizontală și cu `6` cm pe verticală. Într-un triunghi dreptunghic, distanța directă este rădăcina sumei pătratelor celor două deplasări.

Salvează codul ca [`10_masurare.py`](exemple/10_masurare.py). Mai întâi obții `lungime`, apoi o rotunjești pentru afișare. `abs(dx)` arată separat mărimea deplasării orizontale, fără semn.

```python
import math

dx = float("-2.5")
dy = 6
lungime = math.sqrt(dx * dx + dy * dy)
eticheta = "Proba " + str(7)
print(eticheta)
print("Abatere:", abs(dx))
print("Distanta:", round(lungime, 2))
```

<!-- sandbox -->

- **macOS/Linux:** `python3 10_masurare.py`
- **Windows:** `py -3 10_masurare.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 10_masurare.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Proba 7
Abatere: 2.5
Distanta: 6.5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Prezice abaterea fără semn

Pe o axă, marchează `-1.2` și `1.2`. Prezice ce întoarce `abs()` pentru fiecare. Confirmă prin rulare.

- **Control:** Pentru `0`, abaterea este `0`.
- **Indiciu:** Numără distanța până la zero, fără să păstrezi semnul.

### 2. Schimbă precizia rezultatului

Într-o copie, pune `dx = 1` și `dy = 1`. Rulează întâi cu două zecimale, apoi cu una.

- **Teste:** Distanța afișată trebuie să fie `1.41`, respectiv `1.4`.
- **Indiciu:** Schimbă precizia la afișare, nu valorile înainte de calcul.

### 3. Verifică abaterea de temperatură

Scrie un program pentru o temperatură dată ca text valid. Calculează distanța față de `20` °C și afișeaz-o rotunjită la o zecimală. Operatorul `-` scade.

- **Teste:** `"17.24"` → `2.8`; `"20"` → `0.0`; `"21.5"` → `1.5`.
- **Indiciu:** Convertește, scade, elimină semnul, apoi rotunjește.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica de ce `"7"` se poate lipi de `"Proba "`, dar `7` trebuie convertit mai întâi? Ce folosești dacă te interesează distanța față de zero?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Funcții disponibile fără `import` — Real Python](https://realpython.com/python-built-in-functions/): compară `int()`, `float()`, `str()` și `round()`.
- [Reprezentarea aproximativă a zecimalelor](https://docs.python.org/3/tutorial/floatingpoint.html): vezi de ce unele calcule nu sunt exacte.
- [Funcțiile matematice din `math`](https://docs.python.org/3/library/math.html): găsești aici și `math.floor()`.

Imaginează-ți un lift între nivelurile `-3` și `-2`. La `-2.5`, `int(-2.5)` taie fracția spre zero și dă `-2`, dar `math.floor(-2.5)` alege nivelul de jos, `-3`. `round()` face altceva: la o egalitate exactă, `round(2.5)` dă `2`, iar `round(3.5)` dă `4`.

`ValueError` arată că operația nu acceptă valoarea primită. Încearcă separat `float("2,5")` sau `math.sqrt(-1)` și citește ultima linie a erorii.

---

[← Lecția 09](../09-functii-din-pasi-in-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 11 →](../11-colectii-si-evaluare-subprograme/README.md)
