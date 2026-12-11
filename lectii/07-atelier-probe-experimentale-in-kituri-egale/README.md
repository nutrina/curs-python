# Lecția 07 — Atelier: probe experimentale în kituri egale

**Săptămâna din planificare:** S8

[← Lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md) · [Cuprins](../../README.md) · [Lecția 08 →](../08-evaluare-numere-si-alegerea-testelor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 06 ai calculat cel mai mare divizor comun cu resturi. Acum folosești rezultatul ca să pregătești cât mai multe kituri identice pentru un experiment. Verifici la final că ai pus toate probele în kituri.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### De la cantități la numărul de kituri

Imaginează-ți că împarți toate probele în cutii identice. Fiecare cutie primește același număr de probe de tip A și același număr de probe de tip B.

- Dacă faci `k` kituri, `k` trebuie să dividă ambele cantități, fără rest.
- Ca să obții cât mai multe kituri, alegi CMMDC. Îl calculezi cu varianta cu resturi a algoritmului lui Euclid din [lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md).
- Pentru `18` și `12`, poți forma câte `6` grupe din fiecare cantitate. Astfel, ai `6` kituri.

### De la numărul de kituri la probe pe kit

Algoritmul lui Euclid schimbă valorile din `a` și `b`. Păstrează cantitățile inițiale în `probe_a` și `probe_b`, fiindcă încă ai nevoie de ele.

- Împarți fiecare cantitate inițială la numărul de kituri. De exemplu, `18 // 6` dă `3` probe A pe kit.
- Înmulțești înapoi: `6 * 3` dă `18`. Faci același control pentru tipul B.
- Modelul cere două cantități pozitive. Verifică asta înainte de buclă și de împărțiri.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru `18` și `12`, perechea `(a, b)` trece prin `(18, 12)`, `(12, 6)` și `(6, 0)`. După buclă, `kituri` primește `6`. Linia `Control:` arată dacă înmulțirile refac cele două cantități inițiale.

Salvează codul ca [`07_kituri.py`](exemple/07_kituri.py). Datele sunt fixate în primele două linii.

```python
probe_a = 18
probe_b = 12
if probe_a > 0 and probe_b > 0:
    a = probe_a
    b = probe_b
    while b != 0:
        rest = a % b
        a = b
        b = rest
    kituri = a
    pe_kit_a = probe_a // kituri
    pe_kit_b = probe_b // kituri
    print("Kituri:", kituri)
    print("Pe kit:", pe_kit_a, pe_kit_b)
    print("Control:", kituri * pe_kit_a, kituri * pe_kit_b)
else:
    print("Cantitatile trebuie sa fie pozitive")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 07_kituri.py`
- **Windows:** `py -3 07_kituri.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 07_kituri.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Kituri: 6
Pe kit: 3 2
Control: 18 12
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește resturile

Pentru `14` și `21`, fă pe hârtie un tabel cu `a`, `b` și `rest`. Confirmă prin rulare.

- **Control:** Ultima linie trebuie să fie `Control: 14 21`.
- **Indiciu:** Un rest `0` oprește bucla la următoarea verificare.

### 2. Încearcă două limite

Schimbă numai cantitățile din primele două linii.

- **Teste:** `(12, 12)` → `12` kituri cu câte `1` și `1`. Pentru `(0, 12)`, apare doar mesajul de restricție.
- **Indiciu:** Verifică dacă intri în buclă în ambele cazuri.

### 3. Adaptează programul pentru panglici

Afișează lungimea maximă în cm a unei bucăți egale și numărul total de bucăți. Nu lăsa resturi.

- **Teste:** `(18, 12)` → lungime `6`, bucăți `5`; `(7, 5)` → lungime `1`, bucăți `12`.
- **Indiciu:** Aici CMMDC dă lungimea unei bucăți, nu numărul de bucăți.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce alegi cel mai mare divizor, deși ai putea face și un singur kit? Poți explica ce compari cu cele două valori din `Control:`?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Bucle `while` — Real Python](https://realpython.com/python-while-loop/): încearcă să urmărești pe hârtie datele care se schimbă.

Poți folosi `math.gcd()` din biblioteca Python ca reper după ce ai rulat propria variantă de Euclid. Vezi [funcțiile matematice disponibile](https://docs.python.org/3/library/math.html#math.gcd).

---

[← Lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md) · [Cuprins](../../README.md) · [Lecția 08 →](../08-evaluare-numere-si-alegerea-testelor/README.md)
