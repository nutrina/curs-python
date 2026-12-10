# Lecția 20 — Parcurgere fără memorarea tuturor valorilor

**Săptămâna din planificare:** S21

[← Lecția 19](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md) · [Cuprins](../../README.md) · [Lecția 21 →](../21-frecvente-stochezi-numarul-aparitiilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Prelucrezi un flux de măsurători și alegi ce informații păstrezi. Reia bucla din cap. 3 și parcurgerea secvențială din cap. 19.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Dacă ai nevoie numai de sumă și maxim, nu trebuie să păstrezi toate datele.
    - Un acumulator păstrează suma de până acum.
    - Pentru maxim la valori care pot fi și negative, inițializează-l cu prima valoare citită, nu cu 0.
    - Următoarele valori pot schimba maximul sau îl pot lăsa la fel.
    - Aceasta este o parcurgere în O(n) timp și O(1) spațiu suplimentar în modelul în care un întreg ocupă o unitate.
    - Dacă vrei să refolosești datele în altă ordine, o listă de n poziții consumă O(n) spațiu pentru stocare, dar permite acces ulterior.

- În exemplu citim întâi numărul n între 0 și 20, apoi exact n întregi (acceptăm și minus), câte unul pe linie.
    - Presupunem că intrarea respectă formatul; dacă vezi ValueError ai dat text neconvertibil, iar dacă programul așteaptă, probabil îi mai lipsește o linie.
    - Pentru n = 0 nu citim alte linii și nu definim maximul.
    - În for i in range(1, n), i numără câte poziții mai vizitezi; prima valoare a fost deja citită.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Simulezi un flux de temperaturi. După prima valoare, suma și maximul sunt ambele −4. La −2 maximul devine −2, la −9 rămâne −2; totalul se schimbă la fiecare pas. Consola nu afișează cereri: tastează pe rând fiecare linie din intrare.

Salvează codul ca [`20_flux.py`](exemple/20_flux.py) (vezi cap. 1).

```python
n = int(input())
if n == 0:
    print("Fara date")
else:
    prima = int(input())
    total = prima
    maxim = prima
    for i in range(1, n):
        x = int(input())
        total = total + x
        if x > maxim:
            maxim = x
    print("Total:", total)
    print("Maxim:", maxim)
```

macOS/Linux: `python3 20_flux.py`. Windows: `py -3 20_flux.py` (sau `python 20_flux.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
3
-4
-2
-9
```

Rezultat în terminal:

```text
Total: -15
Maxim: -2
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Fara date
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
1
-7
```

Rezultat în terminal:

```text
Total: -7
Maxim: -7
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Ține evidența perechii (total, maxim) când n = 4, cu valorile 2, 2, 1, 5. Control: la primele două valori egale, maximul nu se schimbă. Indiciu: tabelul începe deja după citirea primei valori.
2. Într-o copie inițializează maxim la 0 și rulează un test cu numai valori negative. Repară până când pentru -4, -2, -9 maximul redevine -2. Indiciu: maximul este întotdeauna una dintre valorile observate.
3. Construiește un program care calculează minimul și numărul măsurătorilor de sub 0, fără listă. Teste: [−2, 0, −1] → minim −2, două sub 0; [5] → minim 5, zero sub 0; n = 0 → mesaj. Indiciu: ia în calcul și prima valoare când numeri negativele.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți afișa apoi toate temperaturile în ordine inversă fără să le fi păstrat sau să le recitești? Ce compromis ai ales în exemplu?

---

[← Lecția 19](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md) · [Cuprins](../../README.md) · [Lecția 21 →](../21-frecvente-stochezi-numarul-aparitiilor/README.md)
