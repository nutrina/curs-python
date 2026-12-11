# Lecția 17 — Curățarea datelor și scrierea unui raport

**Săptămâna din planificare:** S18

[← Lecția 16](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md) · [Cuprins](../../README.md) · [Lecția 18 →](../18-evaluare-obiecte-interfata-si-fisiere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 16 ai deschis și ai citit un fișier. Acum verifici fiecare rând și salvezi un rezumat separat. Astfel, o notiță greșită nu ajunge în totalul măsurătorilor.

**În planificare:** Fișiere text. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Citește un rând pe rând

- `with open("probe17.txt", "r", encoding="utf-8") as sursa:` deschide fișierul pentru citire.
- `as sursa` dă numele `sursa` obiectului deschis. Pașii din interiorul blocului sunt scriși mai la dreapta.
- La ieșirea din bloc, Python închide fișierul automat, chiar dacă apare o eroare. Imaginează-ți o carte împrumutată care se întoarce singură la bibliotecă.
- `for linie in sursa:` citește pe rând, fără să adune tot fișierul într-un singur text.

### Separă datele bune de cele greșite

- `linie.strip()` taie spațiile și trecerile la rând nou de la margini.
- Accepți doar texte de una până la trei cifre dintre `0` și `9`, ca în lecția 2.
- De exemplu, `" 12"` devine `"12"`, apoi `int(text)` dă numărul `12`.
- Aduni numărul acceptat la `total`. Pentru `"eroare"` sau un rând gol, crești doar `respinse`.

### Scrie în alt fișier

- `"w"` deschide o foaie nouă: dacă fișierul există deja, îi șterge conținutul. Nu-l folosi pe datele originale.
- `"a"` scrie la sfârșitul foii existente; nu îl folosim în exemplu.
- `raport.write("Total: 19\n")` scrie textul. Pui tu `\n` când vrei să treci la rând nou.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează fișierul [`probe17.txt`](exemple/probe17.txt) în același folder cu programul. Păstrează spațiul din fața lui `12` și apasă Enter după ultimul rând.

```text
 12
eroare
7
```

Salvează codul ca [`17_raport.py`](exemple/17_raport.py). Lucrează într-un folder fără un fișier important numit `raport17.txt`.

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

În terminal, intră în folderul comun (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 17_raport.py` pe macOS/Linux sau `py -3 17_raport.py` pe Windows.

Programul adună `12` și `7`. Numără `eroare` ca rând respins.

Nu tastezi date după pornire. În terminal vezi doar:

```text
Raport salvat
```

Deschide `raport17.txt` din același folder, în editor. Compară cu:

```text
Total: 19
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii, într-un folder de probă.

1. Notează `total` și `respinse` după fiecare rând dintr-un fișier cu `0`, `x` și `3`.
   - **Control:** Rândul `0` nu este respins.
   - **Indiciu:** Verifică textul curățat, nu dacă numărul este nenul.

2. Modifică raportul ca să scrie și numărul rândurilor acceptate.
   - **Teste:** Sursa inițială → `Acceptate: 2`; numai `eroare` → `Acceptate: 0`.
   - **Indiciu:** Adaugă un contor în ramura care schimbă `total`.

3. Copiază doar rândurile valide în `valide17.txt`, fără spații la margini.
   - **Test:** Rândurile `  5 `, `x`, `0` dau două rânduri: `5` și `0`.
   - **Indiciu:** Pune un bloc `with` în celălalt. Folosește nume diferite pentru fișiere.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu deschizi sursa cu `"w"`? Arată unde începe și unde se termină blocul care scrie raportul.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2017%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2017%20%E2%80%94%20Cur%C4%83%C8%9Barea%20datelor%20%C8%99i%20scrierea%20unui%20raport%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F17-curatarea-datelor-si-scrierea-unui-raport%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Scrierea în fișiere](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects): compară citirea și scrierea textului.
- [Fișiere cu Real Python](https://realpython.com/read-write-files-python/): vezi exemple de deschidere cu `with` și de scriere.
- Încearcă `.writelines()` într-un fișier de test. Metoda scrie mai multe texte, dar nu adaugă singură `\n`. Găsești detalii cu `python3 -m pydoc io.TextIOWrapper` sau `py -3 -m pydoc io.TextIOWrapper`.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 16](../16-fisiere-text-deschizi-citesti-si-inchizi/README.md) · [Cuprins](../../README.md) · [Lecția 18 →](../18-evaluare-obiecte-interfata-si-fisiere/README.md)
