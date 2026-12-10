# Lecția 12 — Obiecte: construiești o dată calendaristică

**Săptămâna din planificare:** S13

[← Lecția 11](../11-colectii-si-evaluare-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 13 →](../13-obiecte-care-lucreaza-impreuna/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Recunoști clasa, obiectul, membrii de date și metodele. Ai folosit deja punctul pe un text în cap. 2 și import în cap. 10.

**În planificare:** Introducere în programarea orientată pe obiecte în limbaj de programare. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O clasă descrie un tip de obiect: ce date au asemenea obiecte și ce operații oferă.
    - Un obiect este o instanță concretă.
    - Modulul datetime din biblioteca standard pune la dispoziție clasa date. datetime.date(an, luna, zi) construiește o dată.
    - Poți crea mai multe obiecte din aceeași clasă; fiecare păstrează propriile valori.

- Punctul în zi.month cere un atribut (o valoare, fără paranteze), iar zi.isoformat() cere apelul unei metode (cu paranteze).
    - O dată oferă atribute precum day, month, year și metoda isoformat, care întoarce text în forma AAAA-LL-ZZ.
    - Metoda weekday() are convenția luni = 0, …, duminică = 6.
    - O dată imposibilă, de exemplu 31 aprilie, produce ValueError: testul se face la creare, nu când o afișezi.
    - Atributele unui date nu se rescriu direct; construiești un alt obiect.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi data primei observații a lunii. Ambele obiecte au atributul day, dar valorile sunt diferite. Pentru unele operații ai nevoie de numărul lunii, pentru altele de data completă în text.

Salvează codul ca [`12_calendar.py`](exemple/12_calendar.py) (vezi cap. 1).

```python
import datetime

prima = datetime.date(2027, 3, 1)
a_doua = datetime.date(2027, 3, 15)
print("Luna:", prima.month)
print("Prima:", prima.isoformat())
print("A doua:", a_doua.isoformat())
print("Aceeasi luna:", prima.month == a_doua.month)
print("Ziua saptamanii:", prima.weekday())
```

macOS/Linux: `python3 12_calendar.py`. Windows: `py -3 12_calendar.py` (sau `python 12_calendar.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Luna: 3
Prima: 2027-03-01
A doua: 2027-03-15
Aceeasi luna: True
Ziua saptamanii: 0
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice ce atribute coincid pentru datele 1 martie și 1 aprilie din 2027. Control: day al ambelor este 1. Indiciu: o valoare comună nu înseamnă obiecte cu aceleași date.
2. Înlocuiește data a_doua cu 31 aprilie, rulează și citește ultima linie a erorii. Corectează la 30 aprilie. Test: apare 2027-04-30 și comparația lunilor dă False. Indiciu: verificarea are loc la instanțiere.
3. Construiește două obiecte pentru începutul și sfârșitul unei lecturi. Afișează ambele date ISO și dacă sunt în aceeași zi a săptămânii. Teste: 1 și 8 martie 2027 → True; 1 și 2 martie → False. Indiciu: compară rezultatele metodelor, nu datele.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2012%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2012%20%E2%80%94%20Obiecte%3A%20construie%C8%99ti%20o%20dat%C4%83%20calendaristic%C4%83%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F12-obiecte-construiesti-o-data-calendaristica%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În prima.isoformat(), care este obiectul și care este metoda? Dă și un exemplu de acces fără paranteze.

---

[← Lecția 11](../11-colectii-si-evaluare-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 13 →](../13-obiecte-care-lucreaza-impreuna/README.md)
