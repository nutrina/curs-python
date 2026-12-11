# Lecția 14 — Tkinter: fereastră, etichetă, buton și casetă

**Săptămâna din planificare:** S15

[← Lecția 13](../13-obiecte-care-lucreaza-impreuna/README.md) · [Cuprins](../../README.md) · [Lecția 15 →](../15-tkinter-grila-panza-si-caseta-multilinie/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 13 ai folosit obiecte dintr-un modul pentru date calendaristice. Acum folosești obiecte Tkinter ca să creezi o fereastră cu o casetă și un buton. Poți schimba mesajul din fereastră fără să repornești programul.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Fereastra și controalele ei

O **interfață grafică (GUI)** este partea programului cu care lucrezi prin ferestre și butoane. Tkinter este modulul Python care te ajută să le creezi.

Ai nevoie de un desktop pe care poți vedea ferestrele, nu doar de un terminal. Fă proba Tkinter din [Pregătirea mediului](../../ghid/pregatire-mediu/README.md) înainte de lecție.

- `tkinter.Tk()` creează fereastra. `fereastra.title("Salut")` îi pune un titlu.
- `tkinter.Label(fereastra, text="Numele tau:")` creează un text vizibil, numit **etichetă**.
- `tkinter.Entry(fereastra)` creează o casetă în care tastezi pe un singur rând.
- `tkinter.Button(...)` creează un buton pe care îl poți apăsa.
- Fereastra este **părintele**: obiectul în care așezi controalele.
- `caseta.pack()` așază caseta în fereastră. Folosești `.pack()` și pentru celelalte controale, în ordinea în care vrei să apară.

### Ce se întâmplă la apăsare

- `command=actualizeaza` îi spune butonului ce funcție să apeleze mai târziu. O astfel de funcție se numește **callback**.
- E ca atunci când lași numărul de telefon la recepție. Te sună când se eliberează locul, nu când lași numărul.
- Lasă numele funcției fără paranteze. `actualizeaza()` ar încerca să o ruleze imediat.
- `caseta.get()` citește textul scris în casetă în acel moment.
- `rezultat.config(text=nume)` schimbă textul etichetei.
- `fereastra.mainloop()` ține fereastra deschisă și așteaptă acțiuni, cum ar fi apăsările.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`14_salut.py`](exemple/14_salut.py).

```python
import tkinter


def actualizeaza():
    nume = caseta.get()
    if nume == "":
        rezultat.config(text="Scrie un nume")
    else:
        rezultat.config(text="Salut, " + nume + "!")


fereastra = tkinter.Tk()
fereastra.title("Salut")
tkinter.Label(fereastra, text="Numele tau:").pack()
caseta = tkinter.Entry(fereastra)
caseta.pack()
tkinter.Button(fereastra, text="Afiseaza", command=actualizeaza).pack()
rezultat = tkinter.Label(fereastra, text="Astept numele")
rezultat.pack()
fereastra.mainloop()
```

1. În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
2. Rulează `python3 14_salut.py` pe macOS/Linux sau `py -3 14_salut.py` pe Windows.
3. Mută-te în fereastra `Salut`. Scrie `Mara` în casetă, nu în terminal.
4. Apasă `Afiseaza`. Eticheta trece de la `Astept numele` la `Salut, Mara!`.
5. Golește caseta și apasă din nou. Eticheta devine `Scrie un nume`.
6. Închide fereastra ca să revii la comenzi în terminal.

Dacă nu ai acces la o fereastră, urmărește codul pe hârtie. Notează rezultatul ca predicție, nu ca test rulat.

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale fișierului. După o modificare, închide fereastra veche înainte să rulezi din nou.

1. Scrie `Ioana` în casetă. Prezice ce vezi înainte și după apăsare.
   - **Control:** Simpla tastare nu schimbă eticheta.
   - **Indiciu:** Când este apelată `actualizeaza()`?

2. Scoate linia `rezultat.pack()` și prezice ce lipsește. Rulează, apoi pune linia la loc.
   - **Test:** După reparație, eticheta se vede atât înainte, cât și după apăsare.
   - **Indiciu:** Crearea și așezarea unui control sunt pași diferiți.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Arată linia în care se citește caseta. Explică de ce tastarea și apăsarea nu au același efect.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Tkinter în documentația Python](https://docs.python.org/3/library/tkinter.html): caută cum sunt create și așezate controalele.
- [Ferestre cu Real Python](https://realpython.com/python-gui-tkinter/): vezi alte exemple de butoane și funcții apelate la apăsare.
- Încearcă separat `nume = caseta.get().strip()`. Metoda `.strip()` taie spațiile de la margini. Verifică dacă ` Mara ` și `Mara` duc acum la același mesaj.

### Provocare: bun venit la club

Adaptează mesajul pentru primirea unui membru în club.

- **Teste:** `Ana` → `Bun venit, Ana!`; casetă goală → `Completeaza numele`.
- **Indiciu:** Caută textele trimise către `rezultat.config(...)`.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 13](../13-obiecte-care-lucreaza-impreuna/README.md) · [Cuprins](../../README.md) · [Lecția 15 →](../15-tkinter-grila-panza-si-caseta-multilinie/README.md)
