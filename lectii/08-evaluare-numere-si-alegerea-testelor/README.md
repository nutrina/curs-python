# Lecția 08 — Evaluare: numere și alegerea testelor

**Săptămâna din planificare:** S9

[← Lecția 07](../07-atelier-probe-experimentale-in-kituri-egale/README.md) · [Cuprins](../../README.md) · [Lecția 09 →](../09-functii-din-pasi-in-subprograme/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Reiei lucrul cu cifrele, resturile și divizorii din lecțiile 04–07. Mai întâi urmărești o buclă, apoi repari una și folosești CMMDC într-o problemă nouă. Alegi probe care te ajută să vezi când rezultatul merită încredere.

**În planificare:** Prelucrări ale numerelor. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Ce să recapitulezi

- La cifre, `% 10` extrage cifra din dreapta. `// 10` scurtează copia numărului. Revino la [lecția 04](../04-cifre-extragere-adaugare-si-parcurgere/README.md) dacă le confunzi.
- La divizibilitate, întreabă-te ce număr împarți la ce. Nu folosi `0` la dreapta lui `%` sau `//`.
- Pentru CMMDC, revino la [algoritmul cu resturi din lecția 06](../06-cmmdc-cu-scaderi-si-cu-resturi/README.md).

### Cum îți alegi testele

Gândește-te la verificarea unei lanterne: încerci și cu baterii bune, și cu baterii descărcate. La fel, alegi un caz obișnuit și un caz de la o limită.

Pentru fiecare probă notează separat intrarea, rezultatul așteptat și pe cel observat. Păstrează rezultatul observat chiar dacă diferă de predicție.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru antrenament, numără divizorii pari ai unui număr pozitiv mic. La `8`, doar `2`, `4` și `8` trec ambele teste. La ceilalți candidați, contorul nu se schimbă.

Salvează codul ca [`08_antrenament.py`](exemple/08_antrenament.py). Păstrează exemplul neschimbat și folosește un fișier separat pentru fiecare sarcină de programare.

```python
n = 8
contor = 0
for d in range(1, n + 1):
    if n % d == 0 and d % 2 == 0:
        contor = contor + 1
print("Divizori pari:", contor)
```

<!-- sandbox -->

- **macOS/Linux:** `python3 08_antrenament.py`
- **Windows:** `py -3 08_antrenament.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 08_antrenament.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Divizori pari: 3
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește cifrele pe hârtie

Pentru `5210`, notează fiecare pereche: cifra extrasă și copia după împărțire. Repetă cu `90`.

- **Control:** Pentru `90`, ai exact două perechi. Copia finală este `0`.
- **Indiciu:** Fă o coloană pentru rest și una pentru cât.

### 2. Repară bucla de extragere

Într-o copie a exemplului din lecția 04, imaginează-ți că scrie `while n > 0:`. Corpul schimbă doar `copie`. Repară condiția înainte să rulezi.

- **Teste:** `86` → cifrele `6`, `8`; `9` → cifra `9`.
- **Indiciu:** Care valoare ajunge la `0`?

### 3. Verifică dacă două numere sunt prime între ele

Scrie un program pentru două numere pozitive. Afișează CMMDC și spune dacă numerele sunt prime între ele. Asta înseamnă că au CMMDC egal cu `1`.

- **Teste:** `(14, 25)` → `Da`, `1`; `(18, 24)` → `Nu`, `6`; `(1, 1)` → `Da`, `1`.
- **Indiciu:** Clasifică perechea după calculul CMMDC.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai notat perechile din prima sarcină? Ai salvat cele două programe și ai comparat rezultatele cu testele? Marchează pentru tine sarcina la care mai ai nevoie de o încercare.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2008%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2008%20%E2%80%94%20Evaluare%3A%20numere%20%C8%99i%20alegerea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F08-evaluare-numere-si-alegerea-testelor%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Curs gratuit: repetiții și teste ale condițiilor](https://cs50.harvard.edu/python/2022/notes/2/): recitește despre bucle cu alte exemple.
- [Tutorialul oficial Python](https://docs.python.org/3/tutorial/): caută capitolul despre controlul ordinii instrucțiunilor.
- [Bucle `while` — Real Python](https://realpython.com/python-while-loop/): recitește ce se întâmplă dacă testul nu devine fals.

Încearcă și o probă proprie care arată de ce nu e suficient să verifici doar intrări obișnuite.

---

[← Lecția 07](../07-atelier-probe-experimentale-in-kituri-egale/README.md) · [Cuprins](../../README.md) · [Lecția 09 →](../09-functii-din-pasi-in-subprograme/README.md)
