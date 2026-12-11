# Lecția 18 — Evaluare: obiecte, interfață și fișiere

**Săptămâna din planificare:** S19

[← Lecția 17](../17-curatarea-datelor-si-scrierea-unui-raport/README.md) · [Cuprins](../../README.md) · [Lecția 19 →](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 17 ai curățat datele dintr-un fișier. Acum îți verifici trei deprinderi: citești informații dintr-o dată, repari un buton și numeri valori dintr-un fișier. Le poți folosi împreună într-un jurnal de observații.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Ce verifici înainte să rulezi

- La un obiect, un **atribut** este o informație pe care o citești, ca `data.month`. O **metodă** este o acțiune pe care o apelezi, ca `data.weekday()`.
- Într-o **interfață grafică (GUI)** lucrezi cu ferestre și butoane. Reia lecția 14 pentru legătura dintre buton și funcția lui.
- O **cale relativă**, cum este `"jurnal18.txt"`, pornește din folderul curent al terminalului. Reia lecția 16 dacă fișierul nu este găsit.
- Pentru verificarea cifrelor dintre `0` și `9`, reia lecțiile 2 și 17. Separă regula de acceptare de numărare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru încălzire, numără rândurile cu observații și afișează luna jurnalului. Exemplul exersează obiectele și fișierele în terminal. Interfața se verifică separat, la exercițiul 2.

Salvează [`jurnal18.txt`](exemple/jurnal18.txt) lângă program. Păstrează rândul gol și apasă Enter după ultimul rând.

```text
Lumina

Frunze
```

Salvează codul ca [`18_antrenament.py`](exemple/18_antrenament.py).

```python
import datetime


def numara_observatii(nume):
    total = 0
    with open(nume, "r", encoding="utf-8") as jurnal:
        for linie in jurnal:
            if linie.strip() != "":
                total = total + 1
    return total


data = datetime.date(2027, 5, 12)
print("Luna jurnalului:", data.month)
print("Observatii:", numara_observatii("jurnal18.txt"))
```

În terminal, intră în folderul comun (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 18_antrenament.py` pe macOS/Linux sau `py -3 18_antrenament.py` pe Windows.

Nu tastezi date după pornire. `data.month` dă luna. Rândul gol nu schimbă contorul.

```text
Luna jurnalului: 5
Observatii: 2
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Citește o dată

Pentru `datetime.date(2027, 6, 18)`, prezice valorile pentru `.day` și `.isoformat()`. Scrie un fișier `.py` și confirmă în terminal.

- **Control:** La `2027-06-01`, ziua este `1`, dar în text apare `01`.
- **Indiciu:** Una este o informație, cealaltă este o acțiune. Revino la lecția 12.

### 2. Repară un buton

Copiază programul defect în `18_buton_defect.py`. Rulează-l din folderul lui și apasă `Arata` după ce ai tastat ceva în casetă. Eticheta rămâne goală. Repară programul.

```py
import tkinter


def arata():
    eticheta.config(text=text_initial)


fereastra = tkinter.Tk()
caseta = tkinter.Entry(fereastra)
caseta.pack()
text_initial = caseta.get()
eticheta = tkinter.Label(fereastra, text="Astept")
eticheta.pack()
tkinter.Button(fereastra, text="Arata", command=arata).pack()
fereastra.mainloop()
```

- **Test:** Scrie `A` și apasă `Arata`. Înlocuiește cu `B` și apasă din nou. După reparație vezi întâi `A`, apoi `B`.
- **Indiciu:** Când se citește caseta în varianta defectă?
- **Fără desktop:** Prezice ce apare și marchează că nu ai verificat fereastra. Pentru proba de mediu, vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md).

### 3. Numără codurile valide

Creează un fișier cu câte un cod pe rând. Scrie o funcție care primește numele lui și întoarce câte coduri sunt cifre singure.

- **Teste:** Rândurile ` 3 `, `+`, `10`, `0` → `2`; fișier gol → `0`; rândul `8` → `1`.
- **Indiciu:** Curăță rândul cu `.strip()`. Verifică lungimea și aplică regula pentru cifre din lecția 2.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai notat intrările și ce ai observat, inclusiv cazul fișierului gol? Ai separat proba din fereastră de predicția pe hârtie?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2018%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2018%20%E2%80%94%20Evaluare%3A%20obiecte%2C%20interfa%C8%9B%C4%83%20%C8%99i%20fi%C8%99iere%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F18-evaluare-obiecte-interfata-si-fisiere%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Erori în Python](https://docs.python.org/3/tutorial/errors.html): află cum identifici tipul unei erori.
- [Erori cu Real Python](https://realpython.com/python-exceptions/): citește când apare o eroare în timpul rulării.
- [Tkinter](https://docs.python.org/3/library/tkinter.html): explorează ce se întâmplă după ce apeși un buton.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 17](../17-curatarea-datelor-si-scrierea-unui-raport/README.md) · [Cuprins](../../README.md) · [Lecția 19 →](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md)
