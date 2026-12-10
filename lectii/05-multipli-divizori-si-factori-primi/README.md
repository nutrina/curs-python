# Lecția 05 — Multipli, divizori și factori primi

**Săptămâna din planificare:** S5

[← Lecția 04](../04-cifre-extragere-adaugare-si-parcurgere/README.md) · [Cuprins](../../README.md) · [Lecția 06 →](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Găsești multipli și divizori prin rest; descompui un număr în factori primi. Reia range din cap. 3 și //, %, while din cap. 4.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pentru numere pozitive, d divide n dacă n % d == 0.
    - Atunci n este multiplu al lui d; poți și genera multipli înmulțind d cu 1, 2, 3, … .
    - Un test la d = 0 nu este definit.
    - Numerele prime sunt întregi mai mari decât 1 cu exact doi divizori pozitivi: 1 și numărul însuși.
    - 1 nu este prim.

- Pentru a enumera divizorii unui n mic, încerci toți candidații de la 1 până la n.
    - Pentru factori primi, pornești cu 2; împarți cât timp candidatul divide restul de descompus.
    - Abia apoi treci la candidatul următor.
    - Dacă un candidat compus ar divide restul, un factor mai mic al acestuia ar fi trebuit eliminat deja.
    - Poți opri când d × d depășește restul: dacă restul mai mare decât 1 ar fi compus, ar avea un factor până la rădăcina sa.
    - La final, acel rest este un ultim factor prim.
    - Planifică o verificare: produsul factorilor trebuie să refacă n, inclusiv repetițiile.

- Pentru a decide dacă `n > 1` este prim, cauți un divizor de la 2 în sus.
    - Dacă nu găsești niciunul până la `d * d > n`, numărul este prim: pentru orice produs al unor factori mai mari decât 1, unul dintre factori nu depășește rădăcina numărului.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Intrarea acceptată este un număr întreg între 1 și 999, fără semn, introdus ca text de cel mult trei cifre ASCII. Pentru 12, la d = 2 copia trece 12 → 6 → 3, apoi 3 se afișează ca factor rămas. Numărul 1 are divizorul 1 și nu are factori primi.

Salvează codul ca [`05_factori.py`](exemple/05_factori.py) (vezi cap. 1).

```python
text = input()
if len(text) <= 3 and text.isascii() and text.isdecimal():
    n = int(text)
    if n > 0:
        for d in range(1, n + 1):
            if n % d == 0:
                print("Divizor:", d)
        rest = n
        d = 2
        while d * d <= rest:
            while rest % d == 0:
                print("Factor:", d)
                rest = rest // d
            d = d + 1
        if rest > 1:
            print("Factor:", rest)
    else:
        print("Intrare nevalida")
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 05_factori.py`. Windows: `py -3 05_factori.py` (sau `python 05_factori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
12
```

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

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
1
```

Rezultat în terminal:

```text
Divizor: 1
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
7
```

Rezultat în terminal:

```text
Divizor: 1
Divizor: 7
Factor: 7
```

**Probă 4**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Notează succesiunea valorilor lui rest pentru 18 și verifică prin rulare. Control: produsul factorilor trebuie să fie 18. Indiciu: după ce 2 nu mai divide, păstrează restul curent pentru următorul d.
2. Adaugă un contor de divizori. Teste: 12 → 6, 1 → 1, 7 → 2. Indiciu: numără succesele testului cu %, nu toți candidații.
3. Afișează primii patru multipli pozitivi ai lui n, înaintea divizorilor. Teste: 3 → 3, 6, 9, 12; 1 → 1, 2, 3, 4. Indiciu: lucrează cu patru valori consecutive ale unui multiplicator. Opțional: numără încercările buclei de divizori pentru 12 și 999.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2005%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2005%20%E2%80%94%20Multipli%2C%20divizori%20%C8%99i%20factori%20primi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F05-multipli-divizori-si-factori-primi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica diferența dintre „3 divide 12” și „3 este factor prim al lui 12”? Încearcă aceeași comparație folosind 4 în loc de 3.

---

[← Lecția 04](../04-cifre-extragere-adaugare-si-parcurgere/README.md) · [Cuprins](../../README.md) · [Lecția 06 →](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md)
