# Lecția 15 — Tkinter: grilă, pânză și casetă multilinie

**Săptămâna din planificare:** S16

[← Lecția 14](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md) · [Cuprins](../../README.md) · [Lecția 16 →](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Așezi controale în Frame-uri, citești text multilinie, desenezi și afișezi un mesaj de dialog. Reia Tk, mainloop și verificarea mediului din cap. 14.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Frame grupează controale. grid(row=..., column=...) le așază pe rânduri și coloane, numerotate de la 0.
    - Nu combina pack și grid pentru copii ai aceluiași părinte.
    - În exemplu, cele două Frame-uri sunt puse cu pack în fereastră; în primul, controalele sunt puse cu grid.
    - În al doilea, place(x=..., y=...) așază o etichetă după coordonate în pixeli, utile când zona are dimensiune cunoscută; la redimensionare nu se adaptează automat.

- Text primește mai multe linii.
    - Pentru get("1.0", "end-1c"), poziția 1.0 înseamnă începutul liniei 1, coloana 0, iar end-1c exclude newline-ul final adăugat de Tk.
    - Canvas este suprafața de desen. create_rectangle primește colțurile (x1, y1, x2, y2), originea fiind stânga sus. delete("all") șterge desenele vechi. messagebox.showinfo deschide un dialog; îl închizi cu OK.
    - Textul dintre ghilimele cu \n reprezintă o trecere la rând nou; splitlines() îl împarte în linii, fără să păstreze separatorii.

- Când vrei alt control, consultă python3 -m pydoc tkinter.Text sau py -3 -m pydoc tkinter.Text (cap. 13) și caută metoda cu semnătura ei.
    - Nu presupune că Entry și Text au aceiași parametri la get.

- În `from tkinter import messagebox`, imporți direct componenta `messagebox`, așa că poți scrie `messagebox.showinfo(...)` fără prefixul `tk.`.
    - Pentru exemplul fără fereastră nu se execută acest import.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aplicația desenează o bară de 30 pixeli pentru fiecare dintre primele cel mult 5 linii nealbe ale unei notițe. Lansează normal, scrie „apa”, Enter, apoi „sol” și apasă „Deseneaza”: bara pornește la x = 10 și se termină la x = 70, iar dialogul anunță 2 linii. Dacă ștergi tot și apeși, bara dispare și dialogul anunță 0. Modul --test compară calculul de linii și lungimi; nu deschide dialoguri și nu verifică desenarea.

Salvează codul ca [`15_notite.py`](exemple/15_notite.py) (vezi cap. 1).

```python
import sys

def numara(text):
    linii = 0
    for linie in text.splitlines():
        if linie.strip() != "":
            linii = linii + 1
    return linii

def latime(linii):
    return 30 * min(linii, 5)

if "--test" in sys.argv:
    n = numara("apa\n\nsol")
    print("Linii si pixeli:", n, latime(n))
    print("Gol:", numara("  "), latime(0))
    print("Limita:", latime(6))
else:
    import tkinter as tk
    from tkinter import messagebox

    def deseneaza():
        n = numara(caseta.get("1.0", "end-1c"))
        panza.delete("all")
        if n > 0:
            panza.create_rectangle(10, 10, 10 + latime(n), 34, fill="skyblue")
        messagebox.showinfo("Notita", "Linii: " + str(n))

    fereastra = tk.Tk()
    fereastra.title("Notite de teren")
    intrare = tk.Frame(fereastra)
    intrare.pack()
    caseta = tk.Text(intrare, width=28, height=5)
    caseta.grid(row=0, column=0)
    tk.Button(intrare, text="Deseneaza", command=deseneaza).grid(row=1, column=0)
    legenda = tk.Frame(fereastra, width=190, height=30)
    legenda.pack()
    tk.Label(legenda, text="Maximum 5 linii pe bara").place(x=4, y=4)
    panza = tk.Canvas(fereastra, width=190, height=45, bg="white")
    panza.pack()
    fereastra.mainloop()
```

macOS/Linux: `python3 15_notite.py`. Windows: `py -3 15_notite.py` (sau `python 15_notite.py` dacă așa ai pornit Python în cap. 1).

**Probă 1** — test fără fereastră: macOS/Linux: `python3 15_notite.py --test`. Windows: `py -3 15_notite.py --test` (sau `python 15_notite.py --test` dacă așa ai pornit Python în cap. 1).

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Linii si pixeli: 2 60
Gol: 0 0
Limita: 150
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice numărul de linii și lungimea barei pentru un text cu 6 linii nealbe și una goală. Control: cu 5 linii nealbe bara este deja la 150 pixeli. Fără GUI, adaugă un apel în --test. Indiciu: numără toate liniile nealbe, dar plafonează doar bara.
2. Mută butonul în dreapta casetei. În fereastră, verifică să fie pe același rând și clickul să afișeze în continuare „Linii: 2” pentru două linii. Fără GUI notează coordonatele dorite. Indiciu: păstrează grid și schimbă poziția, nu părintele.
3. Adaptează funcția latime la 20 pixeli pentru fiecare dintre primele maximum 4 linii. Teste în --test: 0 → 0, 3 → 60, 6 → 80. Opțional: actualizează și legenda ferestrei. Indiciu: numara nu depinde de scara desenului.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2015%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2015%20%E2%80%94%20Tkinter%3A%20gril%C4%83%2C%20p%C3%A2nz%C4%83%20%C8%99i%20caset%C4%83%20multilinie%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F15-tkinter-grila-panza-si-caseta-multilinie%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce părinte are Text? Unde verifici formatul indexului său? Poți separa calculul barei de afișarea în Canvas?

---

[← Lecția 14](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md) · [Cuprins](../../README.md) · [Lecția 16 →](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md)
