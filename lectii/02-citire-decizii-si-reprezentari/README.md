# Lecția 02 — Citire, decizii și reprezentări

**Săptămâna din planificare:** S2

[← Lecția 01](../01-primul-tau-program-python/README.md) · [Cuprins](../../README.md) · [Lecția 03 →](../03-repetitii-module-si-costul-unui-algoritm/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 01 ai scris valorile direct în fișier. Acum citești de la tastatură și alegi un mesaj după valoare. Așa verifici măsurători diferite fără să rescrii programul.
Vei schița pașii și în cuvinte, ca într-o rețetă.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Citești text și îl transformi în număr

`input()` citește ce tastezi până la Enter. Primești text chiar dacă scrii o cifră. `int("3")` transformă textul în numărul întreg `3`.

### Întrebări la care răspunzi cu da sau nu

O condiție este o întrebare cu două răspunsuri posibile. În Python, `True` înseamnă adevărat și `False` înseamnă fals.

- `>=` înseamnă „mai mare sau egal”. `4 >= 5` dă `False`.
- `5 == 5` compară două valori. Rezultatul este `True`. Un singur `=` atribuie; nu compară.
- Cu `and`, toate condițiile trebuie să fie adevărate. Exemplu: `3 >= 1 and 3 >= 5` este `False`.

### Alegi un grup de instrucțiuni

Dacă plouă, iei umbrela; altfel, pleci fără ea. Fiecare cale posibilă se numește **ramură**.

- `if` urmat de condiție și `:` înseamnă „dacă”. Scrie instrucțiunile care depind de condiție cu patru spații în plus. Grupul lor se numește **bloc**.
- `else:` înseamnă „altfel”. Scrie-l la același nivel cu `if` și retrage blocul său cu patru spații.
- Poți pune o decizie în interiorul unui bloc. Adaugă încă patru spații pentru instrucțiunile ei.

### Verifici textul înainte de conversie

Verificarea formatului se numește **validare**. Aici accepți o cifră de la `0` la `9`.

O **metodă** este o operație cerută unei valori. Scrii valoarea la stânga punctului și numele operației la dreapta.

- `len(text) == 1` cere exact un caracter. Un caracter este un singur semn din text.
- `text.isascii()` acceptă numai semne din setul ASCII, care include cifrele obișnuite, dar nu literele cu diacritice.
- `text.isdecimal()` verifică să existe cel puțin o cifră și să nu apară altceva.

Împreună, verificările resping `55`, `x` și rândul gol.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Verifici dacă ai cel puțin `5` semințe. Pașii scriși ca într-o rețetă se numesc **pseudocod**. Îi urmărești pe hârtie, nu îi rulezi.

```text
Citeste textul.
Daca textul este o singura cifra ASCII:
    Transforma-l in numar.
    Daca numarul este cel putin 5:
        Afiseaza Destule.
    Altfel:
        Afiseaza Mai trebuie.
Altfel:
    Afiseaza Intrare nevalida.
```

Găsește cele două linii `if` din cod. Prima verifică formatul. A doua alege mesajul pentru un număr valid.

Salvează codul ca [`02_prag.py`](exemple/02_prag.py). După pornire, programul așteaptă în tăcere. Tastează valoarea în terminal și apasă Enter. Repornește-l pentru fiecare probă.

```python
text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    seminte = int(text)
    if seminte >= 5:
        print("Destule")
    else:
        print("Mai trebuie")
else:
    print("Intrare nevalida")
```

<!-- sandbox -->

- **macOS/Linux:** `python3 02_prag.py`
- **Windows:** `py -3 02_prag.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 02_prag.py`.

**Probă 1** — tastează `5`, apoi apasă Enter.

Rezultat în terminal:

```text
Destule
```

**Probă 2** — tastează `4`, apoi apasă Enter.

Rezultat în terminal:

```text
Mai trebuie
```

**Probă 3** — tastează `x`, apoi apasă Enter.

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește deciziile

Parcurge pseudocodul pentru `9`, `0` și `55`. Prezice mesajul înainte să rulezi fiecare caz.

- **Control:** Pentru `55`, nu trebuie să ajungi la conversie.
- **Indiciu:** Verifică întâi lungimea, nu pragul.

### 2. Repară retragerea

Într-o copie, pune doar patru spații înainte de `print("Destule")`. Rulează, citește eroarea și repară linia.

- **Teste:** `4` → `Mai trebuie`; `5` → `Destule`.
- **Indiciu:** Instrucțiunea aparține deciziei din interior.

### 3. Schimbă regula pentru răsaduri

Scrie un program care verifică dacă ai cel puțin `7` răsaduri. Acceptă o singură cifră obișnuită.

- **Teste:** `6` → `Mai trebuie`; `7` → `Destule`; rând gol → `Intrare nevalida`.
- **Indiciu:** Decide ce rămâne la fel în validare și ce schimbi la prag.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce `55` este respins deși `55 >= 5` este adevărat? Dacă nu e clar, urmărește din nou pseudocodul până la prima ramură `Altfel` executată.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2002%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2002%20%E2%80%94%20Citire%2C%20decizii%20%C8%99i%20reprezent%C4%83ri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F02-citire-decizii-si-reprezentari%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Intrare și afișare — Real Python](https://realpython.com/python-input-output/): vezi alte exemple cu `input()` și `print()`.
- [Mai multe tipuri de numere și calcule](https://docs.python.org/3/tutorial/introduction.html#numbers): explorează `float` și împărțirea `/`.
- [Codul intermediar al CPython](https://docs.python.org/3/library/dis.html): vezi ce înseamnă bytecode pentru implementarea obișnuită a limbajului.

Poți desena rețeta pe hârtie: pune fiecare întrebare într-un romb și trasează săgeți pentru „da” și „nu”. Pentru detalii, explorează separat când `and` se oprește la prima condiție falsă.

În terminal, un program numit **interpretor de comenzi** pornește Python. CPython, implementarea obișnuită a limbajului, traduce apoi codul tău într-o reprezentare intermediară, numită **bytecode**. Etapa de traducere se numește compilare. Scrii într-un limbaj de nivel înalt, nu în instrucțiuni apropiate de procesor.

---

[← Lecția 01](../01-primul-tau-program-python/README.md) · [Cuprins](../../README.md) · [Lecția 03 →](../03-repetitii-module-si-costul-unui-algoritm/README.md)
