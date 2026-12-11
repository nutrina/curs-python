# Lecția 12 — Obiecte: construiești o dată calendaristică

**Săptămâna din planificare:** S13

[← Lecția 11](../11-colectii-si-evaluare-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 13 →](../13-obiecte-care-lucreaza-impreuna/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 11 ai pus mai multe valori într-o listă. Acum păstrezi anul, luna și ziua împreună ca o dată calendaristică. Poți astfel compara sau afișa date de observație fără să tratezi fiecare număr separat.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Clasa și obiectul: formularul și o copie completată

Imaginează-ți un formular cu trei rubrici: an, lună, zi. O **clasă** este ca formularul necompletat: spune ce date și ce operații sunt disponibile. Un **obiect** este ca o copie completată: are propriile valori.

- `import datetime` îți dă acces la modulul pentru date și ore, cum ai făcut cu `math` în lecția 10.
- `datetime.date(2027, 3, 1)` folosește clasa `date` din modulul `datetime`. Argumentele sunt în ordine: an, lună, zi.
- Crearea unei date înseamnă construirea unui obiect. O a doua dată din aceeași clasă poate avea altă zi.

### Citești un atribut sau apelezi o metodă

- Un **atribut** este o informație oferită de obiect. `prima.day` citește ziua din lună, fără paranteze. Pentru lună folosești `prima.month`, iar pentru an `prima.year`.
- O **metodă** este o operație cerută obiectului, ca în lecția 02. `prima.isoformat()` produce un text de forma `AAAA-LL-ZZ`, cu an, lună și zi.
- `prima.weekday()` dă numărul zilei din săptămână. Se numără de la `0` pentru luni până la `6` pentru duminică.

Dacă ai nevoie de o altă zi, construiești o altă dată. Nu scrii direct o altă valoare în `prima.day`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Creezi două date de observație din martie `2027`. Afișezi atât valoarea lui `.day` pentru fiecare, cât și data completă în text. Comparația lunilor dă `True`, deși numerele zilelor sunt diferite.

Salvează codul ca [`12_calendar.py`](exemple/12_calendar.py). Observă diferența dintre `prima.day`, care dă `1`, și `prima.weekday()`, care dă `0` deoarece data cade luni.

```python
import datetime

prima = datetime.date(2027, 3, 1)
a_doua = datetime.date(2027, 3, 15)
print("Luna:", prima.month)
print("Zile in luna:", prima.day, a_doua.day)
print("Prima:", prima.isoformat())
print("A doua:", a_doua.isoformat())
print("Aceeasi luna:", prima.month == a_doua.month)
print("Ziua saptamanii:", prima.weekday())
```

<!-- sandbox -->

- **macOS/Linux:** `python3 12_calendar.py`
- **Windows:** `py -3 12_calendar.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 12_calendar.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Luna: 3
Zile in luna: 1 15
Prima: 2027-03-01
A doua: 2027-03-15
Aceeasi luna: True
Ziua saptamanii: 0
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Compară două date

Pentru `2027-03-01` și `2027-04-01`, prezice dacă ziua din lună și luna coincid. Schimbă a doua dată și confirmă prin rulare.

- **Control:** În ambele date, `.day` este `1`.
- **Indiciu:** Compară separat fiecare atribut, nu textele complete.

### 2. Repară un acces la zi

Într-o copie a exemplului, scrie `prima.day()` în loc de `prima.day`. Rulează, citește ultima linie a erorii și repară.

- **Test:** Prima zi din linia `Zile in luna:` redevine `1`.
- **Indiciu:** Un număr este o valoare; nu poți cere acelui număr să fie apelat.

### 3. Compară zilele din săptămână

Construiește două date pentru începutul și sfârșitul unei lecturi. Afișează datele ca text și verifică dacă zilele lor din săptămână coincid.

- **Teste:** `2027-03-01` și `2027-03-08` → `True`; `2027-03-01` și `2027-03-02` → `False`.
- **Indiciu:** Compară rezultatele a două apeluri, nu datele complete.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În `prima.isoformat()`, care este obiectul și care este metoda? Dă și un exemplu de acces la o valoare fără paranteze.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Date calendaristice — Real Python](https://realpython.com/python-datetime/): vezi ce alte atribute și metode oferă `date`.
- [Clase și obiecte](https://docs.python.org/3/tutorial/classes.html): mergi mai departe când vrei să înțelegi cum se definesc clasele.

Crearea unui obiect se mai numește **instanțiere**. Într-o copie, încearcă `datetime.date(2027, 4, 31)`: `ValueError` apare chiar la creare. Aprilie nu are ziua `31`.

---

[← Lecția 11](../11-colectii-si-evaluare-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 13 →](../13-obiecte-care-lucreaza-impreuna/README.md)
