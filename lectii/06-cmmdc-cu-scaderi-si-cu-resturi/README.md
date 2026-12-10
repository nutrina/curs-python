# Lecția 06 — CMMDC cu scăderi și cu resturi

**Săptămâna din planificare:** S6

[← Lecția 05](../05-multipli-divizori-si-factori-primi/README.md) · [Cuprins](../../README.md) · [Lecția 07 →](../07-atelier-probe-experimentale-in-kituri-egale/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Calculezi cel mai mare divizor comun în două moduri și compari numărul actualizărilor. Reia comparațiile și restul din cap. 2 și 4.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- CMMDC pentru două numere pozitive este cel mai mare dintre divizorii lor comuni.
    - Un divizor comun al lui a și b divide și diferența a − b; invers, dacă divide b și a − b, divide și suma lor a.
    - De aceea poți înlocui valoarea mai mare cu diferența fără a schimba mulțimea divizorilor comuni.
    - Când valorile devin egale, acea valoare este CMMDC.
    - Nu folosi această buclă cu o intrare 0: scăderea lui 0 nu face progres.

- A doua metodă folosește a = q × b + r: divizorii comuni ai lui a și b sunt aceiași cu ai lui b și r.
    - Actualizezi perechea la (b, r); r este mai mic decât b.
    - Când b devine 0, valoarea din a este CMMDC.
    - Calculează r înainte să rescrii a. != înseamnă „diferit de”.
    - Folosește câte o pereche de copii, ca a doua metodă să pornească din aceleași date.
    - Compară iterațiile, nu timpi măsurați pe o singură rulare; o iterație nu are exact același cost în cele două variante.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modifică a și b în primele două linii pentru alte încercări (întregi pozitivi mici; nu tastezi date în consolă). Pentru 20 și 12, metoda cu scăderi parcurge (20, 12) → (8, 12) → (8, 4) → (4, 4). Metoda cu resturi parcurge (20, 12) → (12, 8) → (8, 4) → (4, 0).

Salvează codul ca [`06_euclid.py`](exemple/06_euclid.py) (vezi cap. 1).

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

macOS/Linux: `python3 06_euclid.py`. Windows: `py -3 06_euclid.py` (sau `python 06_euclid.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Scaderi: 4 pasi: 3
Resturi: 4 pasi: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice perechile pentru 9 și 6 în ambele variante. Test de control: CMMDC trebuie să fie 3 în ambele. Indiciu: în metoda cu resturi pui fostul y în x.
2. Schimbă datele în 24 și 1, compară iterațiile, apoi testează 8 și 8. Pentru 24 și 1 scăderile sunt mai multe, iar cele două rezultate sunt 1. Pentru 8 și 8 ambele rezultate sunt 8. Indiciu: la valori egale, bucla de scăderi nu pornește.
3. Scrie o variantă doar cu resturi care acceptă și o valoare 0, dar refuză perechea (0, 0) printr-un mesaj. Teste: (0, 9) → 9; (9, 0) → 9; (9, 6) → 3; (0, 0) → mesaj. Indiciu: separă situația ambelor valori nule de oprirea buclei la y = 0.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2006%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2006%20%E2%80%94%20CMMDC%20cu%20sc%C4%83deri%20%C8%99i%20cu%20resturi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F06-cmmdc-cu-scaderi-si-cu-resturi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu e suficient să găsești orice divizor comun? Ce arată cazul (24, 1) despre alegerea metodei?

---

[← Lecția 05](../05-multipli-divizori-si-factori-primi/README.md) · [Cuprins](../../README.md) · [Lecția 07 →](../07-atelier-probe-experimentale-in-kituri-egale/README.md)
