# Lecția 15 — Tkinter: grilă, pânză și casetă multilinie

**Săptămâna din planificare:** S16

[← Lecția 14](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md) · [Cuprins](../../README.md) · [Lecția 16 →](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 14 ai citit o casetă cu un singur rând. Acum așezi controalele pe o grilă și citești o notiță pe mai multe rânduri. Poți număra observațiile, chiar dacă ai lăsat un rând gol între ele.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Așază controalele pe grilă

- Un `Frame` este un container pentru controale, ca un sertar pentru obiectele din aceeași categorie.
- `cadru = tkinter.Frame(fereastra)` creează cadrul. `cadru.pack()` îl așază în fereastră.
- Metoda `.grid(row=0, column=1)` așază un control ca pe o foaie cu pătrățele. Rândurile și coloanele încep de la `0`.
- Aici folosești `.pack()` pentru cadru și `.grid()` pentru controalele din el. Nu amesteca cele două metode în același container.

### Citește caseta cu mai multe rânduri

- `tkinter.Text(cadru, width=28, height=5)` creează o casetă pentru mai multe rânduri. Numerele stabilesc lățimea în caractere și înălțimea în rânduri.
- `caseta.get("1.0", "end-1c")` citește ce ai tastat. Copiază apelul ca atare; poți consulta pozițiile în secțiunea opțională.
- Într-un text Python, `\n` înseamnă trecere la rând nou.
- `text.splitlines()` împarte textul în rânduri. Pentru `"apa\nsol"`, bucla primește mai întâi `"apa"`, apoi `"sol"`.
- Ca să sari peste un rând gol sau doar cu spații, aplică `.strip()` înainte să îl compari cu `""`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`15_notite.py`](exemple/15_notite.py). Ai nevoie de Tkinter și de desktop, ca în lecția 14 (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
import tkinter


def numara():
    text = caseta.get("1.0", "end-1c")
    total = 0
    for linie in text.splitlines():
        if linie.strip() != "":
            total = total + 1
    rezultat.config(text="Linii: " + str(total))


fereastra = tkinter.Tk()
fereastra.title("Notite de teren")
cadru = tkinter.Frame(fereastra)
cadru.pack()
caseta = tkinter.Text(cadru, width=28, height=5)
caseta.grid(row=0, column=0)
tkinter.Button(cadru, text="Numara", command=numara).grid(row=1, column=0)
rezultat = tkinter.Label(cadru, text="Linii: 0")
rezultat.grid(row=2, column=0)
fereastra.mainloop()
```

1. În terminal, intră în folderul fișierului.
2. Rulează `python3 15_notite.py` pe macOS/Linux sau `py -3 15_notite.py` pe Windows.
3. În caseta din fereastră scrie `apa`. Apasă Enter de două ori, apoi scrie `sol`.
4. Apasă `Numara`. Eticheta arată `Linii: 2`, pentru că rândul gol nu intră în total.
5. Șterge conținutul casetei și apasă din nou. Eticheta arată `Linii: 0`.

Dacă nu ai acces la o fereastră, urmărește bucla cu textele `"apa\n\nsol"` și `""`. Nu raporta apăsările ca testate.

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului.

1. Prezice numărul pentru trei observații separate de două rânduri goale. Verifică în fereastră.
   - **Control:** Un rând cu numai spații are același efect ca unul gol.
   - **Indiciu:** Urmărește când se schimbă `total`.

2. Mută butonul la dreapta casetei.
   - **Test:** Butonul este pe același rând cu caseta. Două observații dau tot `Linii: 2`.
   - **Indiciu:** Schimbă coordonatele din `.grid(...)`, nu containerul.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți arăta unde se stabilește poziția butonului? Ce rezultat aștepți dacă ai tastat numai spații?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Tkinter: controale și așezare](https://docs.python.org/3/library/tkinter.html): caută `Canvas`, o pânză pentru desen în fereastră. Poți desena o bară a cărei lățime crește cu numărul de rânduri.
- [Tkinter cu Real Python](https://realpython.com/python-gui-tkinter/): vezi cum arată aceeași fereastră cu diferite metode de așezare.
- În `caseta.get("1.0", "end-1c")`, `"1.0"` este rândul `1`, coloana `0`.
- `"end-1c"` oprește citirea înainte de trecerea la rând nou adăugată de Tk la final.
- Pentru metodele casetei, rulează `python3 -m pydoc tkinter.Text` sau `py -3 -m pydoc tkinter.Text`.
- `.place(x=4, y=4)` poziționează un control la distanțe măsurate în pixeli. Un pixel este o unitate mică de pe ecran.
- [Mesaje în ferestre separate](https://docs.python.org/3/library/tkinter.messagebox.html): cu `from tkinter import messagebox` imporți direct componenta pentru dialoguri. `messagebox.showinfo("Notita", "Linii: 2")` deschide un dialog pe care îl închizi cu `OK`.

### Provocare: numără o singură observație

Numără numai rândurile care conțin exact `apa`, fără spațiile de la margini.

- **Teste:** `"apa\nsol\n apa "` → `2`; `"aer\nsol"` → `0`.
- **Indiciu:** Păstrează `.strip()`. Schimbă condiția din buclă.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 14](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md) · [Cuprins](../../README.md) · [Lecția 16 →](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md)
