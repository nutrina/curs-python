# Lecția 05 — Multipli, divizori și factori primi

**Săptămâna din planificare:** S5

[← Lecția 04](../04-cifre-extragere-adaugare-si-parcurgere/README.md) · [Cuprins](../../README.md) · [Lecția 06 →](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 04 ai folosit restul ca să scoți o cifră. Acum folosești restul ca să afli dacă poți împărți obiecte în grupe egale. Vei găsi divizorii unui număr și îl vei desface în factori primi.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Găsești multipli și divizori

Dacă împarți `12` bomboane în pungi de câte `4`, nu rămâne nimic. `4` este un **divizor** al lui `12`, iar `12` este un **multiplu** al lui `4`.

- `n % candidat == 0` înseamnă că împărțirea nu lasă rest. Candidatul este un număr pe care îl încerci ca posibil divizor.
- Încearcă toate valorile de la `1` până la `n`. Nu încerca `0`: nu poți împărți la `0`.
- Pentru a genera multipli, înmulțești cu `1`, `2`, `3` și așa mai departe. Multiplii pozitivi ai lui `4` încep cu `4`, `8`, `12`.

### Desfaci numărul în factori primi

Un număr **prim** are exact doi divizori pozitivi: `1` și numărul însuși. Un număr **compus** este mai mare decât `1` și are și alți divizori. `1` nu intră în niciuna dintre aceste două categorii.

Factorii primi sunt ca niște piese de bază: îi înmulțești ca să refaci numărul. De exemplu, `12` se reface din `2 * 2 * 3`.

1. Pornești cu o copie a numărului în `ramas` și încerci `d = 2`.
2. Dacă `d` divide `ramas`, afișezi factorul și împarți. Încerci din nou același `d`, fiindcă un factor poate apărea de mai multe ori.
3. Altfel, mărești `d` cu `1`. Te oprești când `ramas` ajunge la `1`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Introdu un întreg pozitiv până la `999`, scris cu cel mult trei cifre obișnuite. Nu folosi semn sau spațiu.

Programul listează mai întâi divizorii folosind `candidat`. La descompunere folosește un alt nume, `d`. Pentru `12`, `ramas` trece prin `12`, `6`, `3`, apoi `1`.

Salvează codul ca [`05_factori.py`](exemple/05_factori.py). Repornește-l pentru fiecare probă.

```python
text = input()
if len(text) <= 3 and text.isascii() and text.isdecimal():
    n = int(text)
    if n > 0:
        for candidat in range(1, n + 1):
            if n % candidat == 0:
                print("Divizor:", candidat)
        ramas = n
        d = 2
        while ramas > 1:
            if ramas % d == 0:
                print("Factor:", d)
                ramas = ramas // d
            else:
                d = d + 1
    else:
        print("Intrare nevalida")
else:
    print("Intrare nevalida")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 05_factori.py`
- **Windows:** `py -3 05_factori.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 05_factori.py`.

Programul așteaptă fără să afișeze o întrebare. Tastează intrarea în terminal și apasă Enter.

**Probă 1** — tastează `12`, apoi apasă Enter.

Rezultat în terminal:

```text
Divizor: 1
Divizor: 2
Divizor: 3
Divizor: 4
Divizor: 6
Divizor: 12
Factor: 2
Factor: 2
Factor: 3
```

**Probă 2** — tastează `1`, apoi apasă Enter.

Rezultat în terminal:

```text
Divizor: 1
```

**Probă 3** — tastează `7`, apoi apasă Enter.

Rezultat în terminal:

```text
Divizor: 1
Divizor: 7
Factor: 7
```

**Probă 4** — tastează `0`, apoi apasă Enter.

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește împărțirile

Urmărește `ramas` pentru `18`. Înmulțește factorii afișați ca să verifici descompunerea.

- **Control:** Produsul trebuie să fie `18`.
- **Indiciu:** După o împărțire fără rest, încerci același `d` din nou.

### 2. Numără divizorii

Adaugă un contor în partea care listează divizorii.

- **Teste:** `12` → `6`; `1` → `1`; `7` → `2`.
- **Indiciu:** Numără numai când testul cu `%` reușește.

### 3. Generează patru multipli

Adaugă înaintea listei de divizori primii patru multipli pozitivi ai lui `n`.

- **Teste:** `3` → `3, 6, 9, 12`; `1` → `1, 2, 3, 4`.
- **Indiciu:** Parcurge patru valori consecutive ale unui multiplicator.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce `4` divide `12`, dar nu apare ca factor prim? Folosește definiția numărului prim și lista de factori afișată.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Bucle și decizii în Python](https://docs.python.org/3/tutorial/controlflow.html): explorează variante de căutare a unui divizor.
- [Bucle `while` — Real Python](https://realpython.com/python-while-loop/): recitește cum se verifică o condiție înainte de repetare.

Poți testa dacă `n > 1` este prim căutând un divizor până la `d * d > n`. Dacă doi factori mai mari decât `1` ar depăși amândoi rădăcina pătrată, produsul lor ar depăși `n`. Rădăcina pătrată este numărul nenegativ al cărui pătrat dă `n`.

La descompunere, dacă un `d` compus ar divide `ramas`, și un factor prim mai mic al lui `d` l-ar divide. Dar acel factor a fost deja împărțit de câte ori a fost posibil.

---

[← Lecția 04](../04-cifre-extragere-adaugare-si-parcurgere/README.md) · [Cuprins](../../README.md) · [Lecția 06 →](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md)
