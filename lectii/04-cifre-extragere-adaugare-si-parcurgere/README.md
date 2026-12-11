# Lecția 04 — Cifre: extragere, adăugare și parcurgere

**Săptămâna din planificare:** S4

[← Lecția 03](../03-repetitii-module-si-costul-unui-algoritm/README.md) · [Cuprins](../../README.md) · [Lecția 05 →](../05-multipli-divizori-si-factori-primi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 03 ai repetat un pas de un număr cunoscut de ori. Acum repeți un pas cât timp mai ai cifre de extras. Poți astfel să numeri cifrele fără să transformi numărul în text în timpul calculului.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Iei câtul și restul

Pui `27` de bomboane în pungi de câte `10`. Umpli `2` pungi și rămân `7` bomboane. La întregi nenegativi, `27 // 10` dă câtul `2`, iar `27 % 10` dă restul `7`.

- `407 % 10` dă cifra din dreapta, `7`.
- `407 // 10` îndepărtează cifra din dreapta: obții `40`.
- Pentru a adăuga o cifră la dreapta, muți cifrele o poziție. `407 * 10 + 8` dă `4078`.

### Repeți extragerea cu `while`

Cu `while`, verifici condiția înaintea fiecărei treceri. E ca atunci când scoți bile dintr-un săculeț: verifici dacă mai ai una înainte să cauți din nou.

- `while copie > 0:` repetă blocul cât timp `copie` este strict mai mare decât `0`.
- La fiecare trecere, afișezi `copie % 10`. Apoi scurtezi copia cu `copie = copie // 10`.
- Dacă `n` este `0`, afișezi separat unica lui cifră. Bucla nu va porni.
- Păstrezi `n` neschimbat, ca să îl poți folosi la adăugare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Tastează între una și șase cifre obișnuite, fără semn sau spații. Nu începe cu `0`, decât dacă tastezi chiar `0`.

`<=` înseamnă „mai mic sau egal”. `text.startswith("0")` întreabă dacă textul începe cu `0`. Al doilea `if` respinge un `0` inițial doar dacă mai există cel puțin o cifră.

La `407`, `copie` trece prin `407`, `40`, `4`, apoi `0`. Cifrele apar de la dreapta la stânga. La final, programul adaugă `8` la dreapta lui `n`.

Salvează codul ca [`04_cifre.py`](exemple/04_cifre.py). Repornește pentru fiecare probă.

```python
text = input()
if len(text) <= 6 and text.isascii() and text.isdecimal():
    if len(text) > 1 and text.startswith("0"):
        print("Intrare nevalida")
    else:
        n = int(text)
        copie = n
        if copie == 0:
            print("Cifra:", 0)
        while copie > 0:
            print("Cifra:", copie % 10)
            copie = copie // 10
        print("Dreapta:", n * 10 + 8)
else:
    print("Intrare nevalida")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 04_cifre.py`
- **Windows:** `py -3 04_cifre.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 04_cifre.py`.

Programul așteaptă fără să afișeze o întrebare. Tastează intrarea în terminal și apasă Enter.

**Probă 1** — tastează `407`, apoi apasă Enter.

Rezultat în terminal:

```text
Cifra: 7
Cifra: 0
Cifra: 4
Dreapta: 4078
```

**Probă 2** — tastează `0`, apoi apasă Enter.

Rezultat în terminal:

```text
Cifra: 0
Dreapta: 8
```

**Probă 3** — tastează `007`, apoi apasă Enter.

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește copia

Pentru `91`, notează cifra extrasă și noua valoare a lui `copie` la fiecare pas. Confirmă cifrele prin rulare.

- **Control:** La `90`, prima cifră afișată trebuie să fie `0`.
- **Indiciu:** Restul este cifra; câtul devine copia.

### 2. Adaugă o altă cifră la dreapta

Schimbă cifra `8` în `2` numai la adăugare.

- **Teste:** `407` → `Dreapta: 4072`; `0` → `Dreapta: 2`.
- **Indiciu:** Nu schimba cum scurtezi copia.

### 3. Numără cifrele egale cu zero

Pornește de la o copie a programului. Înlocuiește afișarea fiecărei cifre cu numărarea cifrelor `0`.

- **Teste:** `1002` → `2`; `0` → `1`; `19` → `0`.
- **Indiciu:** Verifică restul înainte să scurtezi numărul. Păstrează separat cazul `n == 0`.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce nume scade până la `0`? Dacă nu știi de ce `n` rămâne disponibil, urmărește `n` și `copie` în două coloane separate.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Bucle `while` — Real Python](https://realpython.com/python-while-loop/): vezi și alte moduri de a opri o buclă.
- [Operații pe text — Real Python](https://realpython.com/python-strings/): poți explora accesul după poziție, predat la liste în lecția 19.

Pentru a lipi cifra `c` la stânga, află mai întâi numărul `k` de cifre ale lui `n`. Folosește `(c * (10 ** k)) + n`, unde `**` ridică la putere. De exemplu, `8` la stânga lui `407` dă `8407`. Numărul `0` are o singură cifră, deci `8` la stânga lui `0` dă `80`.

---

[← Lecția 03](../03-repetitii-module-si-costul-unui-algoritm/README.md) · [Cuprins](../../README.md) · [Lecția 05 →](../05-multipli-divizori-si-factori-primi/README.md)
