# Lecția 17 — Curățarea datelor și scrierea unui raport

**Săptămâna din planificare:** S18

[← Lecția 16](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md) · [Cuprins](../../README.md) · [Lecția 18 →](../18-evaluare-obiecte-interfata-si-fisiere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Parcurgi datele linie cu linie, le validezi, scrii alt fișier și lași închiderea în seama lui with. Reia fișierele din cap. 16, validarea din cap. 2.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- with open(...) as sursa: deschide fișierul și asociază obiectul numelui sursa; îl închide automat când ieși din bloc, inclusiv dacă apare o eroare în bloc. for linie in sursa: citește pe rând liniile, fără să încarce întregul fișier într-un singur text.
    - Pentru pregătirea datelor, întâi aplici strip(), apoi validezi textul curățat, apoi convertești.
    - Aici acceptăm una până la trei cifre ASCII pe linie, inclusiv 0; liniile goale sunt socotite respinse.

- Modul w deschide pentru scriere și golește un fișier existent cu acel nume; modul a adaugă la sfârșit.
    - Nu deschide datele sursă cu w. write primește text și nu pune singur \n.
    - După închidere, deschide raportul cu editorul și verifică liniile.
    - Opțional, explorează metoda writelines prin python3 -m pydoc io.TextIOWrapper (Windows: py -3 -m pydoc io.TextIOWrapper); numele nu înseamnă că adaugă singură newline după fiecare text.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Creează sursa în același folder. Primul și al treilea rând dau valori sigure, iar „eroare” este numărat separat. Programul compune raport17.txt după ce termină citirea; nu modifica un fișier important cu acest nume. În terminal vezi doar confirmarea, nu conținutul; deschide și raportul rezultat în editor.

Salvează în UTF-8 fișierul de date [`probe17.txt`](exemple/probe17.txt) în același folder cu programul. Copiază rândurile exact, inclusiv eventualele rânduri goale sau spații de la început. Apasă Enter după ultimul rând.

```text
 12
eroare
7
```

Salvează codul ca [`17_raport.py`](exemple/17_raport.py) (vezi cap. 1).

```python
total = 0
respinse = 0
with open("probe17.txt", "r", encoding="utf-8") as sursa:
    for linie in sursa:
        text = linie.strip()
        if len(text) <= 3 and text.isascii() and text.isdecimal():
            total = total + int(text)
        else:
            respinse = respinse + 1
with open("raport17.txt", "w", encoding="utf-8") as raport:
    raport.write("Total: " + str(total) + "\n")
    raport.write("Respinse: " + str(respinse) + "\n")
print("Raport salvat")
```

macOS/Linux: `python3 17_raport.py`. Windows: `py -3 17_raport.py` (sau `python 17_raport.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Raport salvat
```

Conținutul așteptat în `raport17.txt` (în folderul curent):

```text
Total: 19
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește total și respinse pentru linii 0, x și 3, în această ordine. Control: 0 nu este respins. Indiciu: judecă textul curățat, nu valoarea ca număr.
2. Modifică programul ca să scrie și numărul liniilor acceptate. Teste: sursa inițială → „Acceptate: 2”; o sursă numai cu „eroare” → „Acceptate: 0”. Indiciu: actualizează contorul în aceeași ramură cu totalul.
3. Scrie un program care transferă doar numerele valide într-un nou fișier, câte unul pe linie, fără spații. Test: intrările „  5 ”, „x”, „0” produc două linii 5 și 0. Indiciu: poți pune un bloc with în interiorul celuilalt, cu nume diferite pentru cele două obiecte.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce se întâmplă dacă deschizi din greșeală sursa în modul w? Care bloc controlează când se închide raportul?

---

[← Lecția 16](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md) · [Cuprins](../../README.md) · [Lecția 18 →](../18-evaluare-obiecte-interfata-si-fisiere/README.md)
