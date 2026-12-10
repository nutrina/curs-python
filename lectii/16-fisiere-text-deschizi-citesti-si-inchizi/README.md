# Lecția 16 — Fișiere text: deschizi, citești și închizi

**Săptămâna din planificare:** S17

[← Lecția 15](../15-tkinter-grila-panza-si-caseta-multilinie/README.md) · [Cuprins](../../README.md) · [Lecția 17 →](../17-curatarea-datelor-si-scrierea-unui-raport/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Înțelegi diferența dintre un fișier salvat și obiectul Python care îl citește. Reia editarea UTF-8 din cap. 1 și metodele din cap. 12.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Fișierul păstrează datele pe disc după terminarea programului. open("izvor16.txt", "r", encoding="utf-8") caută fișierul în folderul curent al terminalului, îl deschide pentru citire (r) și întoarce un obiect text de tip TextIOWrapper.
    - Dacă fișierul lipsește, vezi FileNotFoundError: verifică directorul, numele și extensia.
    - UTF-8 stabilește cum se transformă octeții în caractere; folosește aceeași codare la salvare și la citire.

- readline() transferă o linie (cu trecerea la rând nou dacă există).
    - Când nu mai sunt date, întoarce șirul gol ""; o linie goală din fișier are de obicei conținutul "\n". read() citește tot ce a mai rămas, nu reia de la început. strip() îndepărtează spațiile și trecerile la rând nou din ambele capete. close() închide obiectul, nu șterge fișierul.
    - Nu apela read după close: nu mai ai o conexiune deschisă.
    - În cap. 17 vei folosi with pentru închidere și în caz de eroare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Creează fișierul de date din chenarul de mai jos lângă program. Prima citire consumă numai „Izvor”; a doua ia cele două rânduri rămase. print poate afișa un text care are înăuntru un rând nou. Nu tastezi numele fișierului ca intrare a programului.

Salvează în UTF-8 fișierul de date [`izvor16.txt`](exemple/izvor16.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
Izvor
Apă limpede
Piatră netedă
```

Salvează codul ca [`16_citire.py`](exemple/16_citire.py) (vezi cap. 1).

```python
fisier = open("izvor16.txt", "r", encoding="utf-8")
titlu = fisier.readline()
rest = fisier.read()
fisier.close()
print("Titlu:", titlu.strip())
print("Continut:")
print(rest.strip())
```

macOS/Linux: `python3 16_citire.py`. Windows: `py -3 16_citire.py` (sau `python 16_citire.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Titlu: Izvor
Continut:
Apă limpede
Piatră netedă
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice ce se afișează după „Continut:” dacă mai adaugi „Frunză” la final. Control: titlul rămâne Izvor. Indiciu: read începe de unde a rămas readline.
2. Într-o copie a programului scrie izmvor16.txt în open, apoi repară eroarea citind numele solicitat din mesaj. Test: titlul trebuie să apară fără eroare după reparație. Indiciu: greșeala este la calea relativă, nu la UTF-8.
3. Creează un fișier cu exact trei linii de text și scrie un program care afișează a doua linie, fără spațiile de la capete. Teste: linii A, „  B  ”, C → B; linii A, linie goală, C → rând gol afișat. Indiciu: fiecare readline avansează o poziție.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2016%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2016%20%E2%80%94%20Fi%C8%99iere%20text%3A%20deschizi%2C%20cite%C8%99ti%20%C8%99i%20%C3%AEnchizi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F16-fisiere-text-deschizi-citesti-si-inchizi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce se întâmplă cu poziția de citire după readline? De ce fișierul rămâne în folder după close?

---

[← Lecția 15](../15-tkinter-grila-panza-si-caseta-multilinie/README.md) · [Cuprins](../../README.md) · [Lecția 17 →](../17-curatarea-datelor-si-scrierea-unui-raport/README.md)
