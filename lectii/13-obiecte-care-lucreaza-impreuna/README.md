# Lecția 13 — Obiecte care lucrează împreună

**Săptămâna din planificare:** S14

[← Lecția 12](../12-obiecte-construiesti-o-data-calendaristica/README.md) · [Cuprins](../../README.md) · [Lecția 14 →](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești două clase predefinite împreună și înveți cum să alegi o metodă din documentație. Reia clasele date și atributul day din cap. 12.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- datetime.timedelta(days=7) construiește o durată. days=7 este un argument numit: precizezi rolul valorii, nu doar poziția ei.
    - Litera s face parte din numele parametrului.
    - Operatorul + este definit și pentru o dată plus o durată: obții alt obiect date.
    - Diferența dintre două date produce un timedelta; atributul days spune câte zile are.
    - Compară prin == datele calendaristice, nu modul în care le afișezi.

- Când cauți o operație nouă, verifică numele clasei, tipul rezultatului și exemplele pentru metoda dorită.
    - Poți deschide documentația instalată cu python3 -m pydoc datetime sau py -3 -m pydoc datetime; dacă intri într-un vizualizator paginat, apasă q pentru a ieși.
    - Opțiunea -m rulează un modul disponibil fără să creezi un fișier propriu.
    - Caută descrierea lui date și a lui timedelta; nu confunda atributul day cu days.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Planifici două vizite. Prima dată rămâne 26 ianuarie; adunarea trece în luna februarie. Diferența dintre vizite întoarce o durată, nu un obiect date și nici un text. Nu introduci date în consolă.

Salvează codul ca [`13_vizite.py`](exemple/13_vizite.py) (vezi cap. 1).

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

macOS/Linux: `python3 13_vizite.py`. Windows: `py -3 13_vizite.py` (sau `python 13_vizite.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Start: 2027-01-26
Urmatoarea: 2027-02-02
Pauza: 7
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice data următoare dacă pauza este de 0 zile sau de 1 zi. Control suplimentar: dacă pornești pe 31 ianuarie și adaugi o zi, obții 1 februarie. Indiciu: aduni durata, nu numărul zilei din lună.
2. Într-o copie scrie interval.day în ultima linie. Repară după ce citești AttributeError (obiectul nu oferă atributul cerut). Test: „Pauza: 7”. Indiciu: în pydoc citește întâi descrierea lui timedelta.
3. Afișează data cu 3 zile înainte de o vizită planificată și distanța în zile. Teste: 2027-03-02 → 2027-02-27 și 3; 2028-03-02 → 2028-02-28 și 3. Indiciu: scade durata din dată; 2028 este bisect.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2013%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2013%20%E2%80%94%20Obiecte%20care%20lucreaz%C4%83%20%C3%AEmpreun%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F13-obiecte-care-lucreaza-impreuna%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți explica ce tip de obiect produce „dată minus dată” și ce tip produce „dată minus durată”? Verifică tipurile după semnificație, nu după numele variabilelor.

---

[← Lecția 12](../12-obiecte-construiesti-o-data-calendaristica/README.md) · [Cuprins](../../README.md) · [Lecția 14 →](../14-tkinter-fereastra-eticheta-buton-si-caseta/README.md)
