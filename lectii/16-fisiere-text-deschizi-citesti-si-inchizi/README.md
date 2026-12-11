# Lecția 16 — Fișiere text: deschizi, citești și închizi

**Săptămâna din planificare:** S17

[← Lecția 15](../15-tkinter-grila-panza-si-caseta-multilinie/README.md) · [Cuprins](../../README.md) · [Lecția 17 →](../17-curatarea-datelor-si-scrierea-unui-raport/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 15 ai citit textul pe care l-ai scris într-o fereastră. Acum îl citești dintr-un fișier. Astfel, poți refolosi notițele salvate ieri fără să le tastezi din nou.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Deschide fișierul

- Un fișier păstrează textul după ce închizi programul. Obiectul întors de `open()` este calea ta de a citi din el.
- `open("izvor16.txt", "r", encoding="utf-8")` deschide fișierul. `"r"` înseamnă că îl deschizi pentru citire.
- UTF-8 este o regulă de salvare a textului care păstrează și diacriticele. Folosește aceeași regulă când salvezi și când citești.
- O **cale relativă** arată unde se află fișierul în raport cu folderul curent al terminalului. De exemplu, `"izvor16.txt"` îl caută chiar în acel folder.
- Dacă vezi `FileNotFoundError`, verifică folderul și numele întreg, inclusiv `.txt`.

### Citește ca dintr-o carte

- Imaginează-ți un semn de carte. După fiecare citire, el rămâne imediat după partea citită.
- `fisier.readline()` citește un rând și mută semnul. Include trecerea la rând nou, dacă există.
- Un **șir de caractere** înseamnă text. Șirul gol, `""`, arată că o citire nu a mai găsit nimic. Un rând gol terminat cu Enter dă `"\n"`, nu `""`.
- `fisier.read()` citește tot ce a mai rămas după semn.
- `titlu.strip()` îndepărtează spațiile și trecerile la rând nou de la capete.
- `fisier.close()` închide obiectul de citire. Fișierul rămâne pe disc.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează [`izvor16.txt`](exemple/izvor16.txt) în același folder cu programul. Folosește UTF-8 și apasă Enter după ultimul rând.

```text
Izvor
Apa limpede
Piatra neteda
```

Salvează codul ca [`16_citire.py`](exemple/16_citire.py).

```python
fisier = open("izvor16.txt", "r", encoding="utf-8")
titlu = fisier.readline()
rest = fisier.read()
fisier.close()
print("Titlu:", titlu.strip())
print("Continut:")
print(rest.strip())
```

În terminal, intră în folderul comun (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 16_citire.py` pe macOS/Linux sau `py -3 16_citire.py` pe Windows.

Nu tastezi date după pornire. Prima citire ia titlul. A doua pornește de la al doilea rând.

```text
Titlu: Izvor
Continut:
Apa limpede
Piatra neteda
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Copiază programul și fișierul de date într-un folder de probă. Adaugă `Frunza` la finalul copiei datelor. Prezice ce va afișa programul, apoi rulează-l din acel folder.
   - **Control:** Titlul rămâne `Izvor`.
   - **Indiciu:** Unde rămâne semnul după `fisier.readline()`?

2. Într-o copie a programului, scrie `"izmvor16.txt"` în apelul `open(...)`, apoi rulează. Repară numele.
   - **Test:** După reparație, programul afișează `Titlu: Izvor` fără eroare.
   - **Indiciu:** Compară numele din mesajul `FileNotFoundError` cu numele fișierului salvat.

3. Creează un fișier cu trei rânduri. Scrie un program care afișează doar al doilea rând, fără spațiile de la capete.
   - **Teste:** `A`, `  B  `, `C` → `B`; `A`, rând gol, `C` → un rând gol.
   - **Indiciu:** Fiecare apel `.readline()` avansează cu un rând.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce citești după ce ai luat deja primul rând? Explică de ce poți redeschide fișierul după `fisier.close()`.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Cum citești și scrii fișiere](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files): compară citirea unui rând cu citirea textului rămas.
- [Fișiere cu Real Python](https://realpython.com/read-write-files-python/): vezi exemple de citire și închidere.
- `TextIOWrapper` este numele tipului de obiect care citește text în acest exemplu. Nu trebuie să memorezi numele.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 15](../15-tkinter-grila-panza-si-caseta-multilinie/README.md) · [Cuprins](../../README.md) · [Lecția 17 →](../17-curatarea-datelor-si-scrierea-unui-raport/README.md)
