# Lecția 19 — Liste: ordine, poziții și moduri de acces

**Săptămâna din planificare:** S20

[← Lecția 18](../18-evaluare-obiecte-interfata-si-fisiere/README.md) · [Cuprins](../../README.md) · [Lecția 20 →](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi observațiile ca listă și explici diferența dintre accesul direct și cel secvențial. Ai folosit o listă ca argument în cap. 11 și poziția unui caracter în cap. 4.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă, ca model conceptual, are elemente într-o ordine: poziția poate reprezenta timpul sau ordinea unei măsurători.
    - Repetițiile sunt permise și lista poate fi goală.
    - Dacă știi poziția și modelul oferă acces direct, ceri elementul de acolo fără să treci prin toți predecesorii.
    - Un flux citit numai în ordine oferă acces secvențial: pentru a atinge a patra observație, treci mai întâi prin primele trei.
    - În Python, lista permite acces direct, iar un fișier parcurs cu for, ca în cap. 17, oferă o vedere secvențială.

- Într-o listă Python, lista[0] este primul element, iar lista[len(lista) - 1] este ultimul dacă lista nu e goală.
    - Un index nevalid produce IndexError; [] nu are index 0. for valoare in lista: vizitează valorile în ordine; nu îți dă automat poziția.
    - Dacă ai nevoie și de poziție, folosește for i in range(0, len(lista)): și accesează lista[i].
    - Numărul unei zile începe la 1 în poveste, indexul Python la 0: ziua este i + 1.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Valorile reprezintă numărul de frunze observate în cinci zile. Pentru ziua 3, accesul direct citește indexul 2. Pentru a afla toate zilele cu minimum 4 frunze, trebuie să examinezi fiecare valoare; o valoare repetată nu anulează una dintre zile.

Salvează codul ca [`19_frunze.py`](exemple/19_frunze.py) (vezi cap. 1).

```python
frunze = [2, 4, 4, 1, 5]
zi = 3
print("In ziua 3:", frunze[zi - 1])
for i in range(0, len(frunze)):
    if frunze[i] >= 4:
        print("Zi cu cel putin 4:", i + 1)
```

macOS/Linux: `python3 19_frunze.py`. Windows: `py -3 19_frunze.py` (sau `python 19_frunze.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
In ziua 3: 4
Zi cu cel putin 4: 2
Zi cu cel putin 4: 3
Zi cu cel putin 4: 5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru [5, 1, 5, 2], prezice rezultatul listei la indexul 2 și zilele care ating pragul 4. Control: pentru [4] există o singură zi eligibilă, ziua 1. Indiciu: numără pozițiile începând cu zero, zilele începând cu unu.
2. Schimbă linia de acces direct ca să afișeze valoarea din ultima zi, cu o etichetă potrivită, nu „In ziua 3”. Tratează lista goală prin mesajul „Fara zile”. Teste: [2, 4, 1] → 1; [] → mesaj. Indiciu: testează len înainte de accesul la index.
3. Scrie un program care afișează zilele în care valoarea a crescut față de ziua precedentă. Teste: [2, 4, 4, 1, 5] → zilele 2 și 5; [4] → nicio zi. Indiciu: pornește de la a doua poziție și compară cu vecinul din stânga.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă știi indexul, când are sens accesul direct? Dacă vrei toate pozițiile care îndeplinesc o condiție, de ce nu ajunge o singură accesare?

---

[← Lecția 18](../18-evaluare-obiecte-interfata-si-fisiere/README.md) · [Cuprins](../../README.md) · [Lecția 20 →](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md)
