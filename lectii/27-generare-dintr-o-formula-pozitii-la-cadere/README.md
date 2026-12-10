# Lecția 27 — Generare dintr-o formulă: poziții la cădere

**Săptămâna din planificare:** S28

[← Lecția 26](../26-generare-prin-filtrarea-candidatilor/README.md) · [Cuprins](../../README.md) · [Lecția 28 →](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o listă de termeni calculați direct din indice și păstrezi unitățile. Reia funcțiile și rotunjirea din cap. 9–10 și append din cap. 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un șir definit prin formulă îți permite să calculezi termenul cu indicele i fără să cunoști termenii anteriori.
    - Într-un model simplificat al căderii de la repaus fără rezistența aerului, distanța în metri după t secunde este 0.5 × g × t².
    - Folosim g = 9.8 m/s².
    - Alegem momentele la fiecare jumătate de secundă.
    - Evităm actualizarea repetată a timpului: pentru indicele i, timpul este i × 0.5.

- Stabilește dacă incluzi t = 0.
    - Dacă vrei cinci observații inclusiv cea inițială, folosești indicii 0, 1, 2, 3, 4.
    - Rotunjești doar pentru prezentare, după calcul.
    - Dacă ai nevoie mai târziu de calcule precise, păstrează și valorile nerotunjite în loc să te bazezi pe cele afișate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o listă de distanțe rotunjite la o zecimală. Pentru i = 3, t = 1.5 și distanța este 11.025 m înainte de rotunjire în calculul matematic. Valorile sunt pentru un model, nu pentru o măsurătoare fizică efectivă.

Salvează codul ca [`27_cadere.py`](exemple/27_cadere.py) (vezi cap. 1).

```python
def distanta(t):
    g = 9.8
    return 0.5 * g * t ** 2

observatii = []
for i in range(0, 5):
    timp = i * 0.5
    observatii.append(round(distanta(timp), 1))
print("Metri:", observatii)
```

macOS/Linux: `python3 27_cadere.py`. Windows: `py -3 27_cadere.py` (sau `python 27_cadere.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Metri: [0.0, 1.2, 4.9, 11.0, 19.6]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Notează momentele generate dacă limita din range devine 3. Control: pentru i = 0 distanța este 0. Indiciu: limita nu este un indice vizitat.
2. Schimbă pasul de timp la 1 secundă și generează trei observații de la repaus. Test: [0.0, 4.9, 19.6]. Indiciu: schimbă atât intervalul indicilor, cât și transformarea indicelui în secunde.
3. Generează ariile unor pătrate cu latura i cm, pentru i de la 1 la n. Teste: n = 4 → [1, 4, 9, 16]; n = 0 → []. Indiciu: păstrează ideea funcției care calculează termenul din indice, dar folosește un alt model și alte unități.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2027%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2027%20%E2%80%94%20Generare%20dintr-o%20formul%C4%83%3A%20pozi%C8%9Bii%20la%20c%C4%83dere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F27-generare-dintr-o-formula-pozitii-la-cadere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă ai nevoie doar de distanța la t = 10, e necesar să construiești toate observațiile de mai devreme? Ce face posibil răspunsul tău?

---

[← Lecția 26](../26-generare-prin-filtrarea-candidatilor/README.md) · [Cuprins](../../README.md) · [Lecția 28 →](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md)
