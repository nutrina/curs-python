# Lecția 07 — Atelier: probe experimentale în kituri egale

**Săptămâna din planificare:** S8

[← Lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md) · [Cuprins](../../README.md) · [Lecția 08 →](../08-evaluare-numere-si-alegerea-testelor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi o problemă interdisciplinară cu CMMDC, apoi verifici ce înseamnă rezultatul în context. Reia algoritmul cu resturi din cap. 6.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Ai două tipuri de probe, x și y bucăți.
    - Vrei cât mai multe kituri identice și nu vrei să rămână probe.
    - Dacă alegi k kituri, k trebuie să dividă ambele cantități.
    - Cel mai mare k posibil este CMMDC.
    - După ce găsești k, conținutul unui kit este x // k și y // k.
    - Datele inițiale trebuie păstrate separat de perechea rescrisă de Euclid.
    - Verifici la final prin înmulțire: numărul de kituri × conținutul pe kit trebuie să refacă fiecare cantitate.

- Pentru acest model acceptăm doar cantități pozitive.
    - Când intrarea nu respectă modelul, mesajul explică restricția și nu încerci împărțirea.
    - Reia cap. 2 pentru blocurile de validare.
    - Aceeași idee se aplică la tăierea a două panglici în bucăți de lungime egală: acolo CMMDC reprezintă lungimea maximă, nu numărul maxim de bucăți.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosește 18 probe A și 12 probe B, date fixate în cod. În calcul, (18, 12) → (12, 6) → (6, 0); după buclă contorizezi câte probe de fiecare tip intră în cele 6 kituri. Linia de control refolosește totalurile prin reconstituire.

Salvează codul ca [`07_kituri.py`](exemple/07_kituri.py) (vezi cap. 1).

```python
probe_a = 18
probe_b = 12
if probe_a > 0 and probe_b > 0:
    a = probe_a
    b = probe_b
    while b != 0:
        rest = a % b
        a = b
        b = rest
    kituri = a
    pe_kit_a = probe_a // kituri
    pe_kit_b = probe_b // kituri
    print("Kituri:", kituri)
    print("Pe kit:", pe_kit_a, pe_kit_b)
    print("Control:", kituri * pe_kit_a, kituri * pe_kit_b)
else:
    print("Cantitatile trebuie sa fie pozitive")
```

macOS/Linux: `python3 07_kituri.py`. Windows: `py -3 07_kituri.py` (sau `python 07_kituri.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Kituri: 6
Pe kit: 3 2
Control: 18 12
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Desenează tabelul a, b, rest pentru 14 și 21. Verifică rulând. Control: ieșirea „Control” trebuie să refacă 14 și 21. Indiciu: un rest de 0 oprește bucla la pasul următor.
2. Testează și documentează cazul cantităților egale (12 și 12) și cazul unei cantități 0. Teste: 12 kituri cu câte 1 și 1; iar pentru 0 și 12 se afișează numai mesajul de restricție. Indiciu: modifică doar intrările de la început.
3. Adaptează programul pentru două panglici cu lungimi exprimate în cm. Afișează lungimea maximă și numărul total de bucăți. Teste: (18, 12) → lungime 6, bucăți 5; (7, 5) → lungime 1, bucăți 12. Indiciu: întâi reformulează ce măsoară fiecare rezultat.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2007%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2007%20%E2%80%94%20Atelier%3A%20probe%20experimentale%20%C3%AEn%20kituri%20egale%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F07-atelier-probe-experimentale-in-kituri-egale%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți spune de ce cel mai mare divizor contează chiar dacă și k = 1 ar permite construirea kiturilor? Dacă nu, recitește cerința de maximizare.

---

[← Lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md) · [Cuprins](../../README.md) · [Lecția 08 →](../08-evaluare-numere-si-alegerea-testelor/README.md)
