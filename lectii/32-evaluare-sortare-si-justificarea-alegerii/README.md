# Lecția 32 — Evaluare: sortare și justificarea alegerii

**Săptămâna din planificare:** S34

[← Lecția 31](../31-atelier-verifici-si-alegi-o-sortare/README.md) · [Cuprins](../../README.md) · [Lecția 33 →](../33-consolidare-proiect-individual-de-masuratori/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Demonstrezi că alegi, urmărești și testezi o metodă de sortare. Reia cap. 29–31. După antrenament, rezervă circa 30 de minute exercițiilor și notează testele rulate.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- În selecție contează granița dintre partea fixată și zona de căutare.
    - În metoda cu frecvențe contează corespondența între valoare și poziție.
    - Dacă trebuie să depanezi o sortare, verifică întâi dacă pierde valori: verifică dacă fiecare valoare apare de același număr de ori în intrare și în rezultat; apoi verifică ordinea vecinilor.
    - În justificare, precizează ce reprezintă n și k și dacă metoda folosește memorie în plus pentru o listă de rezultate.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: funcția de mai jos verifică numai dacă lista este în ordine nedescrescătoare, nu o sortează și nu compară frecvențe. Ea întoarce False imediat ce găsește primul vecin în ordine greșită. Pentru [] bucla nu intră deloc și condiția de ordine este îndeplinită.

Salvează codul ca [`32_ordine.py`](exemple/32_ordine.py) (vezi cap. 1).

```python
def in_ordine(a):
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            return False
    return True

print(in_ordine([0, 2, 2, 5]))
print(in_ordine([2, 1, 4]))
print(in_ordine([]))
```

macOS/Linux: `python3 32_ordine.py`. Windows: `py -3 32_ordine.py` (sau `python 32_ordine.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
True
False
True
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește selecția minimului pe [6, 2, 5, 0] și notează lista după fiecare schimb și poziția fixată. Test de control: după primul schimb, indexul 0 trebuie să conțină 0. Indiciu: caută în toată zona rămasă înainte de schimb.
2. Depanează o reconstrucție care pune fiecare valoare prezentă o singură dată. Modifică numai etapa de reconstrucție și păstrează ordinea crescătoare. Teste: [2, 0, 2] → [0, 2, 2]; [] → []. Indiciu: o frecvență este un număr de repetări, nu doar o condiție de existență.
3. Construiește o sortare pentru coduri întregi de laborator între 10 și 13 inclusiv. Dacă apare un cod nevalid, afișează un mesaj fără listă parțială. Teste: [13, 10, 11, 10] → [10, 10, 11, 13]; [] → []; [10, 14] → mesaj. Argumentează alegerea algoritmului față de cealaltă metodă studiată. Indiciu: domeniul are puține valori, dar nu începe la 0.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți prezenta tabelul urmăririi, codul reparat, programul propriu și rezultatele testelor fără să le confunzi? Scrie o propoziție despre costul metodei pe care ai ales-o.

---

[← Lecția 31](../31-atelier-verifici-si-alegi-o-sortare/README.md) · [Cuprins](../../README.md) · [Lecția 33 →](../33-consolidare-proiect-individual-de-masuratori/README.md)
