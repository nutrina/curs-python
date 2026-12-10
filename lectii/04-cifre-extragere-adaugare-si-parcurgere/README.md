# Lecția 04 — Cifre: extragere, adăugare și parcurgere

**Săptămâna din planificare:** S4

[← Lecția 03](../03-repetitii-module-si-costul-unui-algoritm/README.md) · [Cuprins](../../README.md) · [Lecția 05 →](../05-multipli-divizori-si-factori-primi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Extragerea și adăugarea unei cifre devin operații pe întregi, nu trucuri de text. Folosești atribuirea, validarea și retragerea din cap. 1–3.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pentru n ≥ 0 și d > 0, n // d dă câtul întreg, iar n % d dă restul.
    - La 407 împărțit la 10, câtul este 40 și restul este 7.
    - Așadar n % 10 ia cifra din dreapta; n // 10 o îndepărtează.
    - Pentru cifra sutelor, întâi tai ultimele două cifre cu `n // 100`, apoi iei restul la 10: `(n // 100) % 10`.

- Pentru a lipi cifra c la dreapta, înmulțești n cu 10 și aduni c.
    - La stânga, cifra trebuie mutată peste toate cele k poziții ale lui n: c × 10 la puterea k + n.
    - În Python exponentul se scrie **.
    - Pentru n = 0, k = 1; nu păstrăm zerouri de început în întregi.
    - Exemplu: 4 la stânga lui 0 produce 40.

- while condiție: repetă blocul cât timp condiția este adevărată. > înseamnă „strict mai mare”.
    - Testul se face inclusiv înaintea primei iterații.
    - În bucla de extragere, copia se micșorează la fiecare pas (împărțire întreagă la 10), așa că bucla se termină.
    - Pentru 0 tratezi explicit singura cifră.
    - Lucrând pe o copie păstrezi n pentru calculele ulterioare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Tastează un întreg fără semn, cu maximum 6 cifre și fără zerouri la început (cu excepția lui 0), apoi Enter. Literele și spațiile sunt respinse; verificarea text[0] folosește prima poziție (numerotarea începe la 0) și este sigură aici: după and ajungi la ea numai dacă textul are cel puțin două caractere. Adăugăm cifra 8 la dreapta și la stânga. La 407, copia devine 407 → 40 → 4 → 0, iar k crește până la 3. <= înseamnă „mai mic sau egal”.

Salvează codul ca [`04_cifre.py`](exemple/04_cifre.py) (vezi cap. 1).

```python
text = input()
if len(text) <= 6 and text.isascii() and text.isdecimal():
    if len(text) > 1 and text[0] == "0":
        print("Intrare nevalida")
    else:
        n = int(text)
        copie = n
        k = 0
        if copie == 0:
            print("Cifra:", 0)
            k = 1
        while copie > 0:
            print("Cifra:", copie % 10)
            copie = copie // 10
            k = k + 1
        print("Dreapta:", n * 10 + 8)
        print("Stanga:", 8 * 10 ** k + n)
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 04_cifre.py`. Windows: `py -3 04_cifre.py` (sau `python 04_cifre.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
407
```

Rezultat în terminal:

```text
Cifra: 7
Cifra: 0
Cifra: 4
Dreapta: 4078
Stanga: 8407
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Cifra: 0
Dreapta: 8
Stanga: 80
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
007
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Fă un tabel cu copie și k pentru 91; compară apoi cu ecranul. Test suplimentar: la 90 prima cifră afișată trebuie să fie 0. Indiciu: restul este cifra scoasă, nu câtul.
2. Modifică cifra 8 în 2 la ambele adăugări. Teste: 407 → 4072 și 2407; 0 → 2 și 20. Indiciu: nu schimba actualizarea copiei.
3. Construiește un program care numără cifrele egale cu 0. Teste: 1002 → 2, 0 → 1, 19 → 0. Indiciu: incrementarea contorului depinde de rest; păstrează cazul n = 0 separat.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2004%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2004%20%E2%80%94%20Cifre%3A%20extragere%2C%20ad%C4%83ugare%20%C8%99i%20parcurgere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F04-cifre-extragere-adaugare-si-parcurgere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce variabilă se micșorează până la 0? De ce n rămâne disponibil pentru adăugări? Dacă răspunsurile se confundă, urmărește separat n și copie în tabel.

---

[← Lecția 03](../03-repetitii-module-si-costul-unui-algoritm/README.md) · [Cuprins](../../README.md) · [Lecția 05 →](../05-multipli-divizori-si-factori-primi/README.md)
