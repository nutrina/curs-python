# Lecția 20 — Parcurgere fără memorarea tuturor valorilor

**Săptămâna din planificare:** S21

[← Lecția 19](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md) · [Cuprins](../../README.md) · [Lecția 21 →](../21-frecvente-stochezi-numarul-aparitiilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 19 ai parcurs valorile unei liste. Acum citești temperaturile una câte una, fără să le păstrezi pe toate. Poți afla suma și cea mai mare temperatură chiar dacă nu mai ai nevoie de fiecare măsurătoare.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Primește măsurătorile pe rând

- Un **flux de date** este o succesiune de valori pe care le primești una după alta. Aici îl simulezi tastând un număr pe fiecare rând.
- Amintește-ți lecția 2: `input()` citește textul până la Enter. `int(input())` îl transformă într-un număr întreg.
- Tastează întâi `n`, numărul de măsurători, între `0` și `20`. Apoi tastează exact `n` întregi, câte unul pe rând.
- Aici nu verificăm formatul, ca să urmărim calculul. Dacă vezi `ValueError`, pornește din nou și tastează doar întregi.

### Păstrează suma și maximul

- Un **acumulator** păstrează o sumă care se schimbă la fiecare pas. Seamănă cu un contor de pași care adaugă la total pașii făcuți în fiecare tură.
- `maxim` păstrează cea mai mare valoare văzută. Pornești de la `prima`, nu de la `0`: toate temperaturile pot fi negative.
- Pentru `n == 0`, nu mai citești alte rânduri și nu există maxim.
- `range(1, n)` repetă citirea pentru valorile rămase. Pentru `n = 3`, bucla trece de două ori: prima valoare a fost citită deja.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`20_flux.py`](exemple/20_flux.py).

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

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 20_flux.py` pe macOS/Linux sau `py -3 20_flux.py` pe Windows.

Programul așteaptă fără să afișeze întrebări. Tastează fiecare rând și apasă Enter. Pornește din nou înainte de fiecare probă.

**Probă 1 — trei temperaturi.** Date de tastat:

```text
3
-4
-2
-9
```

După `-4`, suma și maximul sunt ambele `-4`. La `-2`, maximul se schimbă. La `-9`, maximul rămâne `-2`, dar suma se schimbă.

Rezultat în terminal:

```text
Total: -15
Maxim: -2
```

**Probă 2 — fără măsurători.** Tastează `0`. Rezultat:

```text
Fara date
```

**Probă 3 — o singură temperatură.** Date de tastat:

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

Lucrează în copii ale exemplului.

1. Notează `total` și `maxim` după fiecare temperatură din `[2, 2, 1, 5]`, cu `n = 4`.
   - **Control:** La a doua valoare `2`, maximul nu se schimbă.
   - **Indiciu:** Începe tabelul după prima citire.

2. Schimbă `maxim = prima` în `maxim = 0`. Rulează și repară.
   - **Test:** `[-4, -2, -9]` trebuie să dea `Maxim: -2`, nu `0`.
   - **Indiciu:** Maximul trebuie să fie o valoare chiar citită.

3. Calculează minimul și numărul temperaturilor sub `0`, fără să le păstrezi într-o listă.
   - **Teste:** `[-2, 0, -1]` → minim `-2`, două sub `0`; `[5]` → minim `5`, zero sub `0`; `n = 0` → `Fara date`.
   - **Indiciu:** Numără și prima valoare dacă e negativă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce păstrezi după fiecare citire? Ai putea afișa la final toate temperaturile în ordine inversă fără să le recitești?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2020%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2020%20%E2%80%94%20Parcurgere%20f%C4%83r%C4%83%20memorarea%20tuturor%20valorilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F20-parcurgere-fara-memorarea-tuturor-valorilor%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Listele în tutorialul Python](https://docs.python.org/3/tutorial/introduction.html#lists): compară păstrarea tuturor valorilor cu păstrarea unui rezumat.
- [Liste cu Real Python](https://realpython.com/python-list/): vezi cum parcurgi valorile când alegi să le păstrezi.
- Notația `O(...)` descrie cum crește munca sau memoria când cresc datele.
- Pentru `n` temperaturi, treci o dată prin ele: timp `O(n)`.
- Numărul de valori păstrate nu crește: spațiu suplimentar `O(1)`, dacă socotești un întreg ca o unitate.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 19](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md) · [Cuprins](../../README.md) · [Lecția 21 →](../21-frecvente-stochezi-numarul-aparitiilor/README.md)
