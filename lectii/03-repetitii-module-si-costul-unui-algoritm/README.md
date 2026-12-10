# Lecția 03 — Repetiții, module și costul unui algoritm

**Săptămâna din planificare:** S3

[← Lecția 02](../02-citire-decizii-si-reprezentari/README.md) · [Cuprins](../../README.md) · [Lecția 04 →](../04-cifre-extragere-adaugare-si-parcurgere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești o repetiție, propui teste și compari timpul și memoria folosite de două strategii. Reia citirea și retragerea din cap. 2.

**În planificare:** Principii de elaborare a unui program. **Competențele unității:** 1.3, 2.3, 3.3, 4.3, 5.3, 6.3.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- for zi in range(1, n + 1): repetă blocul pentru zi = 1, 2, …, n. range pornește de la primul argument și nu include al doilea.
    - Dacă n = 0, nu există iterații. total = total + zi e o actualizare: întâi citești totalul vechi, apoi salvezi suma ca total nou.
    - Ca să depanezi, fă un tabel pe hârtie cu câte un rând per iterație: zi, total înainte, total după.

- Pentru proiectarea modulară împarte responsabilitățile: alege formatul intrării și validează-l; calculează; prezintă rezultatul.
    - Azi separi operațiile prin blocuri de cod; în cap. 9 le vei pune și în funcții.
    - Pentru testare separă formatul datelor (de exemplu x sau linie goală) de comportament (0, 1, cazul obișnuit și limita superioară acceptată).
    - Un test are intrare, rezultat așteptat și rezultat observat.

- Dacă generalizezi calculul la n zile, bucla adună de n ori: timpul crește liniar, O(n), iar numărul de valori suplimentare stocate rămâne constant, O(1).
    - Două bucle până la n, una în cealaltă, pot avea n × n pași, O(n²); dacă sunt doar una după alta, ai 2n pași, O(n).
    - În această estimare numeri operații elementare ignorând constantele și termenii de ordin mai mic: 3n² + 2n are ordin O(n²).
    - O formulă fără buclă precum n × (n + 1) / 2 cere O(1) operații aritmetice în acest model; nu considerăm aici costul aritmeticii pe numere enorme.
    - Dacă păstrezi câte o valoare pentru fiecare zi, spațiul suplimentar poate crește la O(n).

- Consola primește și afișează linii.
    - O interfață grafică oferă ferestre, etichete, butoane și casete text; un fișier păstrează datele între rulări.
    - Calculele pot rămâne aceleași indiferent de interfață.
    - Vei construi ferestre în cap. 14–15 și vei folosi fișiere în cap. 16–17.

- Funcția `range` cu două argumente începe la primul și se oprește înainte de al doilea.
    - De pildă, `range(1, 4)` oferă 1, 2 și 3.
    - Verifică traseul în tabel înainte să modifici bucla.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În ziua 1 citești o pagină, în ziua 2 două, și așa mai departe. Introduci numărul de zile (o cifră). Pentru 4, totalul evoluează 0 → 1 → 3 → 6 → 10. Linia cu print nu este retrasă în interiorul buclei: de aceea apare un singur total.

Salvează codul ca [`03_lectura.py`](exemple/03_lectura.py) (vezi cap. 1).

```python
text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    n = int(text)
    total = 0
    for zi in range(1, n + 1):
        total = total + zi
    print("Pagini:", total)
else:
    print("Intrare nevalida")
```

macOS/Linux: `python3 03_lectura.py`. Windows: `py -3 03_lectura.py` (sau `python 03_lectura.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
4
```

Rezultat în terminal:

```text
Pagini: 10
```

**Probă 2**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
0
```

Rezultat în terminal:

```text
Pagini: 0
```

**Probă 3**

Tastează rândurile de mai jos, cu Enter după fiecare:

```text
x
```

Rezultat în terminal:

```text
Intrare nevalida
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește în tabel cazul 3; subliniază câte adunări se fac. Control: pentru 1 apare „Pagini: 1”. Indiciu: la fiecare rând copiezi totalul după pas în coloana „înainte” a rândului următor.
2. Depanează oprirea prea devreme: schimbă temporar n + 1 în n. Găsește primul test dintre 0 și 1 care dezvăluie defectul și repară-l. Indiciu: ultima valoare din range este cu 1 sub limita sa superioară.
3. Construiește un program pentru totalul pașilor dacă în ziua i mergi 100 × i pași. Teste: 0 → 0, 3 → 600, 5 → 1500; o literă → intrare nevalidă. Indiciu: păstrează validarea și schimbă doar contribuția unei zile. Opțional: compară numărul de actualizări cu varianta cu formulă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2003%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2003%20%E2%80%94%20Repeti%C8%9Bii%2C%20module%20%C8%99i%20costul%20unui%20algoritm%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F03-repetitii-module-si-costul-unui-algoritm%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți numi intrarea, calculul și ieșirea ca trei părți distincte și poți spune ce test verifică o limită? Dacă nu, colorează cele trei părți ale codului pe hârtie.

---

[← Lecția 02](../02-citire-decizii-si-reprezentari/README.md) · [Cuprins](../../README.md) · [Lecția 04 →](../04-cifre-extragere-adaugare-si-parcurgere/README.md)
