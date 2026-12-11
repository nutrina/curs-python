# Lecția 03 — Repetiții, module și costul unui algoritm

**Săptămâna din planificare:** S3

[← Lecția 02](../02-citire-decizii-si-reprezentari/README.md) · [Cuprins](../../README.md) · [Lecția 04 →](../04-cifre-extragere-adaugare-si-parcurgere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 02 ai ales ce pas faci pe baza unei condiții. Acum repeți același pas cu mai multe valori, ca să calculezi paginile citite în mai multe zile. Afli și cum se schimbă numărul de adunări dacă ai mai multe zile.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Repeți un bloc cu `for`

Când urci o scară, repeți mișcarea la fiecare treaptă. O **buclă** este un bloc care se repetă. O **iterație** este o singură trecere prin bloc.

În `for zi in range(1, 4):`, numele `zi` ia pe rând valorile `1`, `2`, `3`. `range(1, 4)` începe cu `1` și se oprește înainte de `4`. Scrie corpul buclei cu patru spații în plus.

### Ții un total care se schimbă

Începi cu `total = 0`, ca la un contor de pași. La fiecare trecere, `total = total + zi` calculează o nouă sumă și o salvează. La `zi = 2`, dacă `total` era `1`, noul total este `3`.

Pentru `n` zile, `range(1, n + 1)` include și ziua `n`. La `n = 0`, blocul nu se execută. Dublând zilele, dublezi adunările, ca atâtea urcări câte trepte ai.

### Separi sarcinile și alegi probele

Împarte programul în părți cu roluri clare: citești și verifici, calculezi, apoi afișezi. Această împărțire se numește **proiectare modulară**. Vei separa și mai clar părțile cu funcții în [lecția 09](../09-functii-din-pasi-in-subprograme/README.md).

La fiecare probă, notează intrarea, rezultatul așteptat și pe cel observat. Încearcă atât o limită (`0` zile), cât și un format respins (`x`).

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În ziua `1` citești o pagină, în ziua `2` citești două și tot așa. La `4` zile, totalul pornește de la `0` și trece prin `1`, `3`, `6`, `10`.

Salvează codul ca [`03_lectura.py`](exemple/03_lectura.py). Repornește-l pentru fiecare probă. `print("Pagini:", total)` este în afara buclei, deci afișezi un singur total.

```python
text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    n = int(text)
    total = 0
    for zi in range(1, n + 1):
        total = total + zi
    print("Pagini:", total)
else:
    print("Intrare nevalida")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 03_lectura.py`
- **Windows:** `py -3 03_lectura.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 03_lectura.py`.

Programul așteaptă fără să afișeze o întrebare. Tastează intrarea în terminal și apasă Enter.

**Probă 1** — tastează `4`, apoi apasă Enter.

Rezultat în terminal:

```text
Pagini: 10
```

**Probă 2** — tastează `0`, apoi apasă Enter.

Rezultat în terminal:

```text
Pagini: 0
```

**Probă 3** — tastează `x`, apoi apasă Enter.

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește adunările

Pentru `3` zile, fă un tabel cu `zi`, total înainte și total după. Numără adunările.

- **Control:** La `1` zi, obții `Pagini: 1`.
- **Indiciu:** Rezultatul unui rând devine totalul de la începutul rândului următor.

### 2. Repară limita

Înlocuiește temporar `n + 1` cu `n`. Află care test dintre `0` și `1` descoperă greșeala, apoi repară.

- **Test:** După reparație, `1` → `Pagini: 1`.
- **Indiciu:** Limita din dreapta nu este inclusă.

### 3. Calculează pașii de mers

În ziua `i` mergi de `100` de ori mai mulți pași decât numărul zilei. Calculează totalul. Semnul `*` înmulțește: `100 * 2` dă `200`.

- **Teste:** `0` → `0`; `3` → `600`; `5` → `1500`; `x` → `Intrare nevalida`.
- **Indiciu:** Păstrează validarea și schimbă contribuția unei zile.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți arăta care este intrarea, unde calculezi și unde afișezi? Explică de ce la `0` zile obții un total, chiar fără nicio iterație.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Bucle `for` — Real Python](https://realpython.com/python-for-loop/): vezi mai multe exemple cu o limită precizată prin `range()`.
- [Module — Real Python](https://realpython.com/python-modules-packages/): vezi cum poți pune cod refolosibil într-un fișier separat.
- [Python Tutor (în engleză)](https://pythontutor.com/python-compiler.html#mode=edit) — lipește exemplul și apasă **Visualize Execution**, apoi **Next**. Vezi pas cu pas cum se schimbă fiecare variabilă. Nu lipi date personale: codul ajunge pe serverul lor.

**Două strategii, în afara exemplului:** compară suma prin adunări repetate cu formula matematică `n * (n + 1) / 2`. Pentru `4` zile, ambele dau `10`. Bucla face `n` adunări; formula face trei operații aritmetice pentru orice `n`. În ambele păstrezi un număr fix de valori în acest model.

Notația `O(n)` descrie o creștere proporțională cu `n` în acest exemplu. `O(1)` indică o limită constantă, iar `O(n**2)` permite o creștere ca pătratul lui `n`. De exemplu, scanezi de `n` ori câte `n` trepte. Aici numeri operații, nu secunde, și ignori mărimea fiecărui număr în memorie.

---

[← Lecția 02](../02-citire-decizii-si-reprezentari/README.md) · [Cuprins](../../README.md) · [Lecția 04 →](../04-cifre-extragere-adaugare-si-parcurgere/README.md)
