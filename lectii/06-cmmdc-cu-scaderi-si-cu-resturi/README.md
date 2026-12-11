# Lecția 06 — CMMDC cu scăderi și cu resturi

**Săptămâna din planificare:** S6

[← Lecția 05](../05-multipli-divizori-si-factori-primi/README.md) · [Cuprins](../../README.md) · [Lecția 07 →](../07-atelier-probe-experimentale-in-kituri-egale/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 05 ai căutat divizorii unui singur număr. Acum cauți cel mai mare divizor al ambelor numere, util când tai două panglici în bucăți egale, fără resturi. Vei compara două moduri de a calcula rezultatul.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Ce cauți

Un **divizor comun** împarte ambele numere fără rest. Cel mai mare dintre aceștia se numește **CMMDC**. Pentru `20` și `12`, poți tăia ambele panglici în bucăți de `4` cm, dar nu în bucăți egale mai lungi.

### Algoritmul lui Euclid, cu scăderi

Un algoritm este o succesiune de pași preciși. În această variantă a algoritmului lui Euclid, lucrezi cu două copii, `x` și `y`.

1. Cât timp `x != y`, scazi valoarea mai mică din cea mai mare. `!=` înseamnă „diferit de”. Cu `x = 20` și `y = 12`, `x` devine `8`.
2. Când valorile devin egale, `x` dă CMMDC. Pornește doar cu valori pozitive: dacă scazi `0`, nu avansezi.

### Algoritmul lui Euclid, cu resturi

Așază bucăți de `y` cm pe panglica de `x` cm. În loc să scoți câte una, calculezi direct ce rămâne.

1. Pornește din nou din aceleași valori. Cât timp `y != 0`, calculează `rest = x % y`.
2. Pune vechiul `y` în `x`, apoi `rest` în `y`. De exemplu, `(20, 12)` devine `(12, 8)`.
3. Când `y` ajunge la `0`, `x` dă CMMDC.

Compară numărul de treceri prin buclă, nu secundele. O trecere cu o scădere și una cu un rest fac operații diferite.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Atât scăderile, cât și resturile pornesc de la `a = 20` și `b = 12`. Copiile `x` și `y` se schimbă, nu datele de la început.

- **Scăderi:** `(20, 12)` → `(8, 12)` → `(8, 4)` → `(4, 4)`.
- **Resturi:** `(20, 12)` → `(12, 8)` → `(8, 4)` → `(4, 0)`.

Salvează codul ca [`06_euclid.py`](exemple/06_euclid.py). Pentru alte încercări, editează primele două linii și salvează înainte de rulare.

```python
a = 20
b = 12
if a > 0 and b > 0:
    x = a
    y = b
    pasi = 0
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
        pasi = pasi + 1
    print("Scaderi:", x, "pasi:", pasi)
    x = a
    y = b
    pasi = 0
    while y != 0:
        rest = x % y
        x = y
        y = rest
        pasi = pasi + 1
    print("Resturi:", x, "pasi:", pasi)
else:
    print("Alege numere pozitive")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 06_euclid.py`
- **Windows:** `py -3 06_euclid.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 06_euclid.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Scaderi: 4 pasi: 3
Resturi: 4 pasi: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Prezice perechile

Pentru `9` și `6`, notează perechile `x`, `y` din ambele variante. Modifică datele în fișier și compară cu rularea.

- **Control:** CMMDC este `3` în ambele variante.
- **Indiciu:** La metoda cu resturi, `x` primește vechiul `y`.

### 2. Compară numărul de pași

Încearcă mai întâi `24` și `1`, apoi `8` și `8`.

- **Teste:** Pentru prima pereche, CMMDC este `1`, iar scăderile sunt mai multe. Pentru a doua, CMMDC este `8`.
- **Indiciu:** La valori egale, bucla cu scăderi nu pornește.

### 3. Acceptă și un zero

Păstrează numai metoda cu resturi. Acceptă valori nenegative, dar afișează un mesaj pentru perechea `(0, 0)`.

- **Teste:** `(0, 9)` → `9`; `(9, 0)` → `9`; `(9, 6)` → `3`; `(0, 0)` → mesaj.
- **Indiciu:** Separă cazul ambelor valori nule de oprirea buclei când `y == 0`.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu ajunge să alegi orice divizor comun? Ce arată testul `(24, 1)` despre numărul de pași din cele două variante?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Bucle `while` — Real Python](https://realpython.com/python-while-loop/): urmărește condiția de oprire în alte exemple.

**De ce funcționează?** Dacă `x >= y`, un divizor comun al lui `x` și `y` divide și `x - y`. Invers, un divizor al lui `y` și `x - y` divide și suma lor, `x`.

Pentru `y > 0`, în `x = q * y + rest`, `q` este câtul întreg, `x // y`. Din `rest = x - q * y` rezultă că aceiași divizori comuni se păstrează și în perechea `y`, `rest`.

---

[← Lecția 05](../05-multipli-divizori-si-factori-primi/README.md) · [Cuprins](../../README.md) · [Lecția 07 →](../07-atelier-probe-experimentale-in-kituri-egale/README.md)
