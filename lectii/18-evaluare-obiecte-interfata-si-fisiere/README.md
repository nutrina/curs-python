# Lecția 18 — Evaluare: obiecte, interfață și fișiere

**Săptămâna din planificare:** S19

[← Lecția 17](../17-curatarea-datelor-si-scrierea-unui-raport/README.md) · [Cuprins](../../README.md) · [Lecția 19 →](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Demonstrezi că separi datele de afișare și că alegi metodele potrivite pentru obiecte și fișiere. Reia cap. 12, 14, 16–17. Lucrează circa 30 de minute la sarcini după exemplul distinct.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Când alegi între consolă, fereastră și fișier, pornește de la ce ai nevoie: o intrare punând rapid o întrebare, o acțiune la click sau date păstrate între rulări.
    - În toate variantele poți testa separat o funcție care primește date și întoarce un rezultat.
    - Într-o cerință cu fișier, notează calea relativă, modul de deschidere și locul validării.
    - Pentru un obiect, verifică dacă membrul cerut este atribut sau metodă.
    - Dacă nu ai mediu grafic, descrie interacțiunea și testează funcția ca la cap. 14; nu raporta clickuri ca executate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: numără linii de observații care nu sunt goale. Metoda strip oferă un text fără spații la margini; după linia goală, contorul nu se schimbă. Nicio casetă sau conversie numerică nu este necesară.

Salvează în UTF-8 fișierul de date [`jurnal18.txt`](exemple/jurnal18.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
Lumină

Frunze
```

Salvează codul ca [`18_antrenament.py`](exemple/18_antrenament.py) (vezi cap. 1).

```python
def numara_observatii(nume):
    total = 0
    with open(nume, "r", encoding="utf-8") as jurnal:
        for linie in jurnal:
            if linie.strip() != "":
                total = total + 1
    return total

print("Observatii:", numara_observatii("jurnal18.txt"))
```

macOS/Linux: `python3 18_antrenament.py`. Windows: `py -3 18_antrenament.py` (sau `python 18_antrenament.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Observatii: 2
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru o dată datetime.date(2027, 6, 18), notează ce solicită expresiile .day și .isoformat(), apoi testează în editor. Control suplimentar: pentru 1 iunie, day trebuie să fie 1; afișarea ISO trebuie să păstreze două poziții pentru zi. Indiciu: o expresie cere un atribut, cealaltă execută o metodă.
2. Depanează o casetă Entry al cărei buton arată mereu textul citit înainte de mainloop. Descrie unde trebuie mutat apelul get și testează cu A la primul click și B la al doilea; eticheta trebuie să urmeze ambele schimbări. Fără GUI, testează funcția care produce textul pentru A și B și explică ordinea evenimentelor. Indiciu: clickul, nu lansarea, hotărăște momentul citirii.
3. Construiește o funcție care primește numele unui fișier cu valori candidate și întoarce câte sunt cifre ASCII singure între 0 și 9, după strip. Teste: linii „ 3 ”, „+”, „10”, „0” → 2; fișier gol → 0; o singură linie „8” → 1. Indiciu: verifică formatul după curățare și numără doar liniile acceptate.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai notat intrări și rezultate observate, inclusiv cazul gol? Pentru interfață, ai consemnat explicit dacă ai rulat fereastra sau doar calculul?

---

[← Lecția 17](../17-curatarea-datelor-si-scrierea-unui-raport/README.md) · [Cuprins](../../README.md) · [Lecția 19 →](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md)
