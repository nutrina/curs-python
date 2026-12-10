# Lecția 28 — Generare recurentă: fiecare pas depinde de trecut

**Săptămâna din planificare:** S30

[← Lecția 27](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md) · [Cuprins](../../README.md) · [Lecția 29 →](../29-sortare-prin-selectia-minimului/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi o secvență din termeni anteriori, verifici inițializarea și explici ordinea actualizărilor. Reia while din cap. 4 și listele din cap. 19 și 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O recurență spune cum obții următorul termen din cei dinainte.
    - În șirul Fibonacci din lecție, alegem primele două valori 0 și 1; fiecare termen ulterior este suma ultimelor două.
    - Atenție: există convenții care pornesc cu 1 și 1; declară convenția înainte de testare.
    - Pentru n = 0 lista e goală, pentru n = 1 păstrezi doar primul termen.

- Ține două variabile, a pentru termenul curent și b pentru următorul.
    - Adaugi a în listă.
    - Calculezi întâi suma celor două valori vechi într-o variabilă temporară, apoi treci la perechea nouă.
    - Dacă rescrii a înainte de a calcula suma, poți aduna perechea greșită.
    - Pentru a obține toată lista stochezi n termeni; pentru a afișa doar termenul curent la fiecare pas, lista nu este necesară.
    - Aici comparăm numărul de poziții, nu dimensiunea în biți a numerelor, care cresc.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generează șapte termeni. După prima adăugare, perechea trece de la (0, 1) la (1, 1); după a doua trece la (1, 2). Condiția len(termeni) < n oprește după exact n adăugări.

Salvează codul ca [`28_recurenta.py`](exemple/28_recurenta.py) (vezi cap. 1).

```python
n = 7
termeni = []
a = 0
b = 1
while len(termeni) < n:
    termeni.append(a)
    urmator = a + b
    a = b
    b = urmator
print("Termeni:", termeni)
```

macOS/Linux: `python3 28_recurenta.py`. Windows: `py -3 28_recurenta.py` (sau `python 28_recurenta.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Termeni: [0, 1, 1, 2, 3, 5, 8]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește perechea (a, b) pentru primele patru iterații fără să rulezi. Control: la n = 1 lista conține numai 0. Indiciu: termenul se adaugă înainte să muți perechea.
2. Într-o copie elimină temporara și încearcă secvența a = b urmată de b = a + b. Găsește un n care scoate la iveală eroarea și repară. Test: la n = 3 obții [0, 1, 1]. Indiciu: citește matematica folosind în sumă valorile vechi.
3. Modelează o populație simulată: ziua 0 are 3 indivizi, în fiecare zi numărul se dublează și apoi pierde 1; generează n zile incluzând ziua 0. Teste: n = 4 → [3, 5, 9, 17]; n = 0 → []. Indiciu: pentru această recurență ai nevoie de un singur termen precedent.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2028%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2028%20%E2%80%94%20Generare%20recurent%C4%83%3A%20fiecare%20pas%20depinde%20de%20trecut%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F28-generare-recurenta-fiecare-pas-depinde-de-trecut%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Prin ce diferă calculul unui termen aici de formula directă din cap. 27? Ce stare trebuie păstrată pentru următoarea iterație?

---

[← Lecția 27](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md) · [Cuprins](../../README.md) · [Lecția 29 →](../29-sortare-prin-selectia-minimului/README.md)
