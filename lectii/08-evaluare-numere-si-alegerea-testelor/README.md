# Lecția 08 — Evaluare: numere și alegerea testelor

**Săptămâna din planificare:** S9

[← Lecția 07](../07-atelier-probe-experimentale-in-kituri-egale/README.md) · [Cuprins](../../README.md) · [Lecția 09 →](../09-functii-din-pasi-in-subprograme/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Arăți că poți analiza, verifica și transfera algoritmi pe întregi. Recapitulează cap. 3–7. Încearcă exemplul de antrenament, apoi rezervă circa 30 de minute sarcinilor fără a modifica exemplul original.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Pe ciornă notează ce date accepți, ce vrei să obții și ce mărime se schimbă în buclă.
    - Pentru o proprietate a cifrelor, separă ultima cifră și scurtează copia (cap. 4).
    - Pentru proprietăți de divizibilitate, întreabă-te exact ce număr este împărțit la ce; verifică mereu că împărțitorul nu este 0 (cap. 5–6).
    - După program, testează un caz obișnuit și o limită.
    - La fiecare sarcină păstrează intrarea și rezultatul observat, chiar dacă diferă de cel așteptat.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: numără divizorii pari ai unui număr pozitiv mic. Valoarea este fixată la începutul fișierului. Pentru 8, candidații 2, 4 și 8 îndeplinesc ambele condiții; la ceilalți contorul rămâne neschimbat. Nu este rezolvarea uneia dintre sarcinile de mai jos.

Salvează codul ca [`08_antrenament.py`](exemple/08_antrenament.py) (vezi cap. 1).

```python
n = 8
contor = 0
for d in range(1, n + 1):
    if n % d == 0 and d % 2 == 0:
        contor = contor + 1
print("Divizori pari:", contor)
```

macOS/Linux: `python3 08_antrenament.py`. Windows: `py -3 08_antrenament.py` (sau `python 08_antrenament.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Divizori pari: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește algoritmul cifrelor: pentru 5210, notează toate perechile (cifră extrasă, copie după împărțire), apoi repetă cu 90. Control pentru 90: exact două perechi, iar copia finală este 0. Indiciu: fă două coloane, pentru rest și cât.
2. Depanează pe hârtie, apoi în fișierul tău: cineva compară numărul n cu 0 în condiția buclei de cifre, dar schimbă doar copia. Corectează condiția, astfel încât programul să afișeze cifrele de la dreapta la stânga. Nu rula varianta defectă. Teste: 86 → 6, 8; 9 → 9. Indiciu: urmărește care nume chiar se modifică.
3. Construiește un program care spune dacă două numere pozitive sunt prime între ele (CMMDC = 1) și afișează CMMDC. Teste: (14, 25) → Da, 1; (18, 24) → Nu, 6; (1, 1) → Da, 1. Indiciu: lasă clasificarea după bucla de calcul.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai predat un tabel pentru sarcina 1, un fișier pentru fiecare dintre sarcinile 2–3 și teste observate? Marchează unde ai avut nevoie de ajutor; nu schimba datele unui test ca să ascunzi un defect.

---

[← Lecția 07](../07-atelier-probe-experimentale-in-kituri-egale/README.md) · [Cuprins](../../README.md) · [Lecția 09 →](../09-functii-din-pasi-in-subprograme/README.md)
