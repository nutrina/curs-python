# Lecția 13 — Obiecte care lucrează împreună

**Săptămâna din planificare:** S14

[← Lecția 12](../12-obiecte-construiesti-o-data-calendaristica/README.md) · [Cuprins](../../README.md) · [Lecția 14 →](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 12 ai creat o dată calendaristică. Acum deplasezi data unei vizite cu câteva zile. Python ține seama de schimbarea lunii, așa că nu numeri zilele manual.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### O dată și o durată

- `datetime.date(2027, 1, 26)` reprezintă o zi din calendar.
- `datetime.timedelta(days=7)` reprezintă o durată de șapte zile.
- În `days=7`, scrii numele `days` lângă valoare. Aceasta este o valoare transmisă printr-un **argument numit**.
- Imaginează-ți că muți un semn pe calendar cu șapte căsuțe. În cod, `start + pauza` îți dă data de la noua căsuță.
- `start - pauza` te duce înapoi cu șapte căsuțe.

### Diferența dintre două date

- `urmatoarea - start` dă o durată, nu o altă dată.
- `interval.days` citește numărul de zile din durată. `start.day` citește ziua din lună.
- `AttributeError` apare când ceri un atribut pe care obiectul nu îl are.
- Când nu știi numele exact, caută clasa obiectului în [documentație](https://docs.python.org/3/library/datetime.html). Verifică dacă numele apare acolo și ce îți dă.
- Cu `==` compari două date, nu textele obținute după afișare.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`13_vizite.py`](exemple/13_vizite.py) într-un editor de text.

```python
import datetime

start = datetime.date(2027, 1, 26)
pauza = datetime.timedelta(days=7)
urmatoarea = start + pauza
interval = urmatoarea - start
print("Start:", start.isoformat())
print("Urmatoarea:", urmatoarea.isoformat())
print("Pauza:", interval.days)
```

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 13_vizite.py` pe macOS/Linux sau `py -3 13_vizite.py` pe Windows.

`start` rămâne în ianuarie. `urmatoarea` trece în februarie. `interval` păstrează distanța dintre ele, în zile.

Nu tastezi date după pornire. Compară rezultatul:

```text
Start: 2027-01-26
Urmatoarea: 2027-02-02
Pauza: 7
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului, ca să păstrezi proba inițială.

1. Prezice data următoare pentru pauze de `0` și `1` zi. Confirmă prin rulare.
   - **Control:** Dacă pornești pe `2027-01-31` și adaugi o zi, obții `2027-02-01`.
   - **Indiciu:** Adună durata la dată, nu la ziua din lună.

2. În ultima linie, schimbă `interval.days` în `interval.day`. Rulează și repară eroarea.
   - **Test:** După reparație, ultima linie este `Pauza: 7`.
   - **Indiciu:** În mesajul `AttributeError`, identifică tipul obiectului. Caută atributele acelui tip.

3. Afișează data cu trei zile înainte de o vizită și distanța în zile.
   - **Teste:** `2027-03-02` → `2027-02-27` și `3`; `2028-03-02` → `2028-02-28` și `3`.
   - **Indiciu:** Scade o durată din dată. În `2028`, februarie are `29` de zile.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Spune ce obții când scazi două date. Ce obții când scazi o durată dintr-o dată?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Date și durate în Python](https://docs.python.org/3/library/datetime.html): caută `date` și `timedelta`.
- [Date și ore cu Real Python](https://realpython.com/python-datetime/): vezi cum creezi date și calculezi diferențe între ele.
- Poți citi documentația instalată cu `python3 -m pydoc datetime` sau `py -3 -m pydoc datetime`. Opțiunea `-m` pornește modulul `pydoc`. Dacă textul apare pe pagini, apasă `q` pentru a ieși.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 12](../12-obiecte-construiesti-o-data-calendaristica/README.md) · [Cuprins](../../README.md) · [Lecția 14 →](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md)
