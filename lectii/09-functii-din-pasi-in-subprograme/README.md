# Lecția 09 — Funcții: din pași în subprograme

**Săptămâna din planificare:** S10

[← Lecția 08](../08-evaluare-numere-si-alegerea-testelor/README.md) · [Cuprins](../../README.md) · [Lecția 10 →](../10-functii-de-biblioteca-masuratori-si-conversii/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Până acum ai folosit operații gata făcute, de exemplu `print()` și `input()`. Acum scrii propria funcție și o folosești de mai multe ori cu date diferite. Astfel, nu rescrii același calcul pentru dimineață și seară.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Îi dai funcției un nume

O funcție grupează instrucțiuni refolosibile. Este un tip de **subprogram**, adică o parte separată din program. E ca un aparat de cafea: îl pregătești o dată, apoi îl pornești când ai nevoie.

- `def mililitri(pe_pahar, pahare):` definește funcția. Prima linie se numește **antet**.
- `pe_pahar` și `pahare` sunt **parametri**: numele prin care funcția va primi datele.
- Instrucțiunile retrase cu patru spații alcătuiesc **corpul**. Nu pornesc doar fiindcă ai definit funcția.

### Îi dai date la fiecare apel

`mililitri(250, 3)` este un **apel**. Valorile date la apel se numesc **argumente**. Ele ajung la parametri în ordinea scrisă: `250` pentru `pe_pahar`, `3` pentru `pahare`.

`total = pe_pahar * pahare` face o înmulțire. `total` este o variabilă **locală**: o folosești în interiorul acelui apel. E ca o ciornă nouă pentru fiecare calcul.

### Trimiți rezultatul înapoi

- `return total` încheie apelul și dă rezultatul înapoi. În `dimineata = mililitri(250, 3)`, rezultatul ajunge în `dimineata`.
- Partea de cod care cere operația se numește **apelant**. Ea alege dacă păstrează, adună sau afișează rezultatul.
- `print()` afișează pe ecran. Nu înlocuiește `return` când vrei să refolosești valoarea într-un calcul.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Calculezi câtă apă bei din pahare de mărimi diferite. Primul apel întoarce `750`, pe care îl păstrezi în `dimineata`. Al doilea calculează `400` cu alte date, fără să schimbe primul rezultat.

Salvează codul ca [`09_portii.py`](exemple/09_portii.py). La final, partea din afara funcției adună și afișează rezultatele.

```python
def mililitri(pe_pahar, pahare):
    total = pe_pahar * pahare
    return total

dimineata = mililitri(250, 3)
seara = mililitri(200, 2)
print("Dimineata:", dimineata)
print("Seara:", seara)
print("Total:", dimineata + seara)
```

<!-- sandbox -->

- **macOS/Linux:** `python3 09_portii.py`
- **Windows:** `py -3 09_portii.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 09_portii.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Dimineata: 750
Seara: 400
Total: 1150
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește un apel

Pentru `mililitri(125, 4)`, notează numele parametrilor, valorile lor și rezultatul întors.

- **Control:** Dacă al doilea argument devine `0`, rezultatul este `0`.
- **Indiciu:** Potrivește întâi argumentele cu parametrii de pe aceleași poziții.

### 2. Repară valoarea întoarsă

Într-o copie, schimbă `return total` în `return pahare`. Rulează și explică de ce totalul afișat nu mai înseamnă mililitri. Repară.

- **Test:** După reparație, ultima linie trebuie să fie `Total: 1150`.
- **Indiciu:** Ce nume conține rezultatul înmulțirii?

### 3. Calculează distanța pentru două serii de ture

Scrie o funcție care primește distanța unei ture și numărul de ture. Adună rezultatele a două apeluri în afara funcției.

- **Teste:** `(400, 3)` → `1200`; `(200, 4)` → `800`; împreună → `2000`.
- **Indiciu:** Funcția calculează; apelantul afișează.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă redenumești `total` atât la atribuire, cât și la `return`, se schimbă rezultatul? Poți explica cine afișează valoarea și de ce?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Definirea funcțiilor — Real Python](https://realpython.com/defining-your-own-python-function/): vezi alte exemple cu valori întoarse.
- [Unde sunt accesibile numele](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces): aprofundează diferența dintre numele locale și cele globale.
- [Python Tutor (în engleză)](https://pythontutor.com/python-compiler.html#mode=edit) — lipește exemplul și apasă **Visualize Execution**, apoi **Next**. Vezi pas cu pas cum se schimbă fiecare variabilă. Nu lipi date personale: codul ajunge pe serverul lor.

Într-o copie, încearcă să schimbi `return total` în `print(total)`. Funcția afișează suma, dar fără `return` explicit întoarce `None`: nu ai un rezultat numeric de adunat.

---

[← Lecția 08](../08-evaluare-numere-si-alegerea-testelor/README.md) · [Cuprins](../../README.md) · [Lecția 10 →](../10-functii-de-biblioteca-masuratori-si-conversii/README.md)
