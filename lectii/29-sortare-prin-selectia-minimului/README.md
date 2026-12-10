# Lecția 29 — Sortare prin selecția minimului

**Săptămâna din planificare:** S31

[← Lecția 28](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md) · [Cuprins](../../README.md) · [Lecția 30 →](../30-sortare-cu-lista-de-frecvente/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Implementezi manual selecția minimului și justifici de ce partea stângă devine sortată. Reia indexarea (cap. 19 și 22), copiile (cap. 24) și O(n²) (cap. 3).

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- La pasul i, pozițiile anterioare conțin deja cele mai mici i valori, în ordine.
    - Cauți poziția minimului dintre i și ultima poziție inclusiv.
    - Pornești presupunând că minimul este la i; pentru fiecare j ulterior actualizezi poziția numai dacă găsești o valoare mai mică.
    - Schimbi apoi valorile de la i și de la poziția aleasă.
    - O variabilă temporară păstrează vechea valoare de la i; altfel prima atribuire o pierde.
    - Nu schimba în timpul căutării, ci doar după ce ai cercetat tot intervalul.

- Când au rămas zero sau o poziție nesortată, ai terminat.
    - Într-o listă de n elemente, faci (n − 1) + (n − 2) + … + 1 comparații, adică n(n − 1)/2, inclusiv pentru o listă deja sortată.
    - Este O(n²) timp; în afara listei sortate pe loc, algoritmul folosește O(1) spațiu suplimentar în acest model.
    - Exemplul face intenționat o copie în O(n) spațiu pentru a păstra datele inițiale.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Minimul primei zone este 1 la indexul 1; schimbul produce [1, 5, 4, 1]. La pasul doi găsești celălalt 1; la pasul trei alegi 4, deja pe poziție. Afișezi întreaga listă după fiecare poziție fixată, ca să vezi granița între partea ordonată și rest.

Salvează codul ca [`29_selectie.py`](exemple/29_selectie.py) (vezi cap. 1).

```python
valori = [5, 1, 4, 1]
a = valori.copy()
for i in range(0, len(a) - 1):
    poz_min = i
    for j in range(i + 1, len(a)):
        if a[j] < a[poz_min]:
            poz_min = j
    temporar = a[i]
    a[i] = a[poz_min]
    a[poz_min] = temporar
    print("Pas", i + 1, ":", a)
print("Sortata:", a)
```

macOS/Linux: `python3 29_selectie.py`. Windows: `py -3 29_selectie.py` (sau `python 29_selectie.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Pas 1 : [1, 5, 4, 1]
Pas 2 : [1, 1, 4, 5]
Pas 3 : [1, 1, 4, 5]
Sortata: [1, 1, 4, 5]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Fă un tabel cu i și poz_min după fiecare pas pentru [7, 3, 2]. Control: la primul pas minimul era la indexul 2, nu la indexul 1. Indiciu: actualizezi candidatul de mai multe ori în aceeași căutare.
2. Evită schimburile inutile atunci când poziția minimului este chiar i. Teste: rezultatul pentru [5, 1, 4, 1] rămâne [1, 1, 4, 5]; [1, 2, 3] nu mai necesită niciun schimb. Indiciu: nu pune afișarea pasului în aceeași ramură cu schimbul dacă vrei să vezi și pașii fără schimb.
3. Adaptează selecția ca să sortezi descrescător și păstrează originalul. Teste: [2, −1, 2] → [2, 2, −1]; [] → []. Indiciu: reformulează ce valoare fixezi următoarea, fără să schimbi direcția parcurgerii.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce nu mai cauți minimul și în partea deja fixată? Explică ce rămâne adevărat după fiecare pas.

---

[← Lecția 28](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md) · [Cuprins](../../README.md) · [Lecția 30 →](../30-sortare-cu-lista-de-frecvente/README.md)
