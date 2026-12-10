# Lecția 31 — Atelier: verifici și alegi o sortare

**Săptămâna din planificare:** S33

[← Lecția 30](../30-sortare-cu-lista-de-frecvente/README.md) · [Cuprins](../../README.md) · [Lecția 32 →](../32-evaluare-sortare-si-justificarea-alegerii/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Testezi rezultatele și explici o alegere pe baza domeniului, dimensiunii și memoriei. Reia selecția (cap. 29) și frecvențele (cap. 30).

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă sortată crescător îndeplinește două condiții: vecinii sunt în ordine nedescrescătoare și rezultatul conține exact aceleași valori cu aceleași repetiții ca sursa.
    - Lungimea singură nu dovedește a doua proprietate.
    - Dacă testezi implementarea ta, poți calcula rezultatul de referință cu sorted din cap. 24, apoi verifica egalitatea.
    - Nu folosi sorted în algoritmul pe care pretinzi că îl testezi.
    - Cazuri utile: listă goală, un singur element, deja sortată, inversă, repetiții, negative și valori extreme.

- Pentru date întregi dintr-un interval mic, frecvențele pot face puține operații față de numărul de comparații al selecției.
    - Când intervalul nu este mic sau sortezi valori cu zecimale, selecția bazată pe comparații poate funcționa fără vector de frecvențe.
    - În practică, Python oferă sorted; în atelier studiezi metodele ca să poți argumenta diferențele.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Exersezi testarea pe selecție. Funcția sortează o copie și o întoarce, iar testele compară cu sortarea de referință. Lista teste conține la rândul ei patru liste; cu for date in teste, fiecare dată de test este o listă întreagă. Contorul numără doar testele identice cu referința.

Salvează codul ca [`31_teste_sortare.py`](exemple/31_teste_sortare.py) (vezi cap. 1).

```python
def selectie(date):
    a = date.copy()
    for i in range(0, len(a) - 1):
        ales = i
        for j in range(i + 1, len(a)):
            if a[j] < a[ales]:
                ales = j
        temp = a[i]
        a[i] = a[ales]
        a[ales] = temp
    return a

teste = [[], [3], [3, 2, 1], [4, -2, 4]]
corecte = 0
for date in teste:
    rezultat = selectie(date)
    bun = rezultat == sorted(date)
    print(date, "->", rezultat, bun)
    if bun:
        corecte = corecte + 1
print("Trecute:", corecte)
```

macOS/Linux: `python3 31_teste_sortare.py`. Windows: `py -3 31_teste_sortare.py` (sau `python 31_teste_sortare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
[] -> [] True
[3] -> [3] True
[3, 2, 1] -> [1, 2, 3] True
[4, -2, 4] -> [-2, 4, 4] True
Trecute: 4
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice dacă [1, 1, 2] este o sortare validă a lui [2, 2, 1]; testează manual egalitatea cu referința. Control: lungimile coincid, dar asta nu decide răspunsul. Indiciu: numără repetițiile.
2. Într-o copie greșește intenționat limita interioară ca să ignore ultima poziție. Verifică dacă printre cele patru cazuri apare False; repară și revino la „Trecute: 4”. Indiciu: minimul se poate afla la ultima poziție.
3. Construiește un mic set de teste pentru sortarea prin frecvențe pe 0–5, inclusiv un caz respins. Teste minime: [5, 0, 5] → [0, 5, 5]; [] → []; [6, 0] → mesaj. Indiciu: verifică rezultatele valide prin sorted, dar verifică separat contractul pentru intrările nevalide. Opțional: justifică alegerea dintre metode pentru 1000 de note întregi de la 1 la 10 și pentru cinci altitudini zecimale.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2031%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2031%20%E2%80%94%20Atelier%3A%20verifici%20%C8%99i%20alegi%20o%20sortare%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F31-atelier-verifici-si-alegi-o-sortare%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce verifică o referință comparativ cu testul că vecinii sunt în ordine? Care caz din set îți spune dacă ai păstrat repetițiile?

---

[← Lecția 30](../30-sortare-cu-lista-de-frecvente/README.md) · [Cuprins](../../README.md) · [Lecția 32 →](../32-evaluare-sortare-si-justificarea-alegerii/README.md)
