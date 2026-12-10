# Lecția 14 — Tkinter: fereastră, etichetă, buton și casetă

**Săptămâna din planificare:** S15

[← Lecția 13](../13-obiecte-care-lucreaza-impreuna/README.md) · [Cuprins](../../README.md) · [Lecția 15 →](../15-tkinter-grila-panza-si-caseta-multilinie/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Construiești o interfață în care un buton determină citirea unei casete și actualizarea unei etichete. Reia apelurile și obiectele din cap. 9 și 12. Ai nevoie de sesiune grafică locală și Python cu Tcl/Tk.

**În planificare:** Biblioteca Tkinter din Python pentru interfețe grafice. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Înainte să copiezi codul, încearcă python3 -m tkinter (Windows: py -3 -m tkinter; adaptează dacă folosești python, cap. 1).
    - Ar trebui să vezi o fereastră de probă; închide-o.
    - Dacă apare ModuleNotFoundError pentru tkinter sau _tkinter, folosește un Python cu suport Tcl/Tk (în Linux poate fi un pachet separat, de exemplu python3-tk pe Debian/Ubuntu pentru Python-ul de sistem; cere ajutor dacă nu poți instala).
    - Un mesaj despre display indică lipsa unei sesiuni grafice utilizabile.
    - Nu folosi un terminal la distanță pentru interacțiune; poți face testul fără fereastră descris mai jos.

- Tk creează fereastra.
    - Label afișează text, Entry primește o singură linie, Button declanșează o acțiune.
    - Primul argument la aceste controale este părintele, adică obiectul în care sunt așezate. pack așază controalele unul după altul; fără o metodă de așezare, controlul nu devine vizibil. mainloop așteaptă evenimente.
    - După lansare lucrezi în fereastră, nu tastezi intrările în terminal; terminalul își recapătă comanda după ce închizi fereastra.

- command=actualizeaza transmite funcția însăși, fără paranteze: Tk o apelează ulterior.
    - Funcția citește caseta prin get și schimbă eticheta prin config(text=...).
    - Ea citește obiectele create la nivelul fișierului, dar nu reasignează acele nume. strip() taie spațiile de la capetele textului. import sys permite citirea argumentelor de terminal din sys.argv; in verifică dacă un element apare într-o colecție.
    - Folosim --test ca să rulezi numai calculul, fără import tkinter și fără fereastră.

- În `import tkinter as tk`, cuvântul `as` dă modulului un nume mai scurt.
    - `tk.Label(...)` înseamnă că iei clasa `Label` din acel modul.
    - Pentru calculul fără fereastră nu ai nevoie de Tcl/Tk.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pornește în mod normal, scrie Mara în casetă și apasă „Afiseaza”. Eticheta devine „Salut, Mara!”. Șterge numele și apasă iar: eticheta devine „Scrie un nume”. Închide fereastra din butonul de închidere al sistemului. Modul --test verifică doar textele returnate de funcție, nu așezarea, evenimentele, culorile sau compatibilitatea ferestrei.

Salvează codul ca [`14_salut.py`](exemple/14_salut.py) (vezi cap. 1).

```python
import sys

def mesaj(nume):
    nume = nume.strip()
    if nume == "":
        return "Scrie un nume"
    return "Salut, " + nume + "!"

if "--test" in sys.argv:
    print(mesaj(" Mara "))
    print(mesaj("   "))
else:
    import tkinter as tk

    def actualizeaza():
        rezultat.config(text=mesaj(caseta.get()))

    fereastra = tk.Tk()
    fereastra.title("Salut")
    tk.Label(fereastra, text="Numele tau:").pack()
    caseta = tk.Entry(fereastra)
    caseta.pack()
    tk.Button(fereastra, text="Afiseaza", command=actualizeaza).pack()
    rezultat = tk.Label(fereastra, text="Astept numele")
    rezultat.pack()
    fereastra.mainloop()
```

macOS/Linux: `python3 14_salut.py`. Windows: `py -3 14_salut.py` (sau `python 14_salut.py` dacă așa ai pornit Python în cap. 1).

**Probă 1** — test fără fereastră: macOS/Linux: `python3 14_salut.py --test`. Windows: `py -3 14_salut.py --test` (sau `python 14_salut.py --test` dacă așa ai pornit Python în cap. 1).

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Salut, Mara!
Scrie un nume
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice cum se schimbă eticheta dacă apeși de două ori, întâi cu „ Ioana ” în casetă, apoi după ce o golești. Control: la lansare eticheta este „Astept numele”; editarea singură încă nu schimbă eticheta. Fără GUI, schimbă datele din ramura --test. Indiciu: caseta este citită în funcția butonului.
2. Depanează: imaginează-ți că linia rezultat.pack() lipsește. Ce control nu apare? Restaurează linia și verifică prin lansare; textul rezultat trebuie să fie vizibil înainte și după click. Fără GUI, marchează drept predicție. Indiciu: a construi un obiect nu înseamnă a-l așeza.
3. Adaptează fereastra într-un mesaj de bun venit la club. Teste pentru noua funcție: " Ana " → „Bun venit, Ana!”; "" → „Completeaza numele”. Folosește --test, apoi testează clickul dacă ai sesiune grafică. Indiciu: păstrează funcția separată de controale.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2014%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2014%20%E2%80%94%20Tkinter%3A%20fereastr%C4%83%2C%20etichet%C4%83%2C%20buton%20%C8%99i%20caset%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F14-tkinter-fereastra-eticheta-buton-si-caseta%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce poți confirma fără fereastră și ce nu? Poți explica diferența dintre command=actualizeaza și a scrie un apel cu paranteze?

---

[← Lecția 13](../13-obiecte-care-lucreaza-impreuna/README.md) · [Cuprins](../../README.md) · [Lecția 15 →](../15-tkinter-grila-panza-si-caseta-multilinie/README.md)
