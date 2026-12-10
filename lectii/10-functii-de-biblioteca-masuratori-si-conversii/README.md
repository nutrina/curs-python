# Lecția 10 — Funcții de bibliotecă: măsurători și conversii

**Săptămâna din planificare:** S11

[← Lecția 09](../09-functii-din-pasi-in-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 11 →](../11-colectii-si-evaluare-subprograme/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Alegi operația potrivită dintre radical, valoare absolută, parte întreagă, rotunjire și conversie. Reia apelul din cap. 9.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Funcțiile int, float, str, abs și round sunt disponibile fără import. float("2.5") convertește textul la un număr cu zecimale, iar str(25) face textul "25".
    - Conversia cere format valid: float("2,5") produce ValueError. int(3.9) taie fracția spre zero; int(-3.9) este -3.
    - Pentru partea întreagă matematică (cel mai mare întreg ≤ x) folosești math.floor: pentru -3.9 dă -4. abs(x) dă distanța față de zero.

- import math îți pune la dispoziție modulul math din biblioteca standard. math.sqrt(x) calculează rădăcina pătrată pentru x ≥ 0 (x < 0 produce ValueError). round(x, 2) rotunjește o valoare la două zecimale, fără să promită afișarea zerourilor finale.
    - Pentru valori exact la mijloc, round alege vecinul par (de exemplu round(2.5) = 2 și round(3.5) = 4); multe fracții zecimale nu se reprezintă exact.
    - Nu folosi round ca înlocuitor pentru floor.

- Text + text lipește textele fără spațiu automat; număr + număr adună.
    - Un text și un număr nu se adună direct.
    - Când vrei un text precum "Proba 7", convertești 7 cu str sau tipărești separat prin virgulă la print.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Un punct este deplasat cu −2.5 cm pe orizontală și cu 6 cm pe verticală. Datele sunt deja în cod. Într-un triunghi dreptunghic, distanța este radicalul sumei pătratelor deplasărilor. Funcțiile din exemplu produc rezultate diferite pe aceeași valoare negativă.

Salvează codul ca [`10_masurare.py`](exemple/10_masurare.py) (vezi cap. 1).

```python
import math

dx = float("-2.5")
dy = 6
lungime = math.sqrt(dx ** 2 + dy ** 2)
eticheta = "Proba " + str(7)
print(eticheta)
print("Abatere:", abs(dx))
print("Spre zero:", int(dx))
print("In jos:", math.floor(dx))
print("Distanta:", round(lungime, 2))
```

macOS/Linux: `python3 10_masurare.py`. Windows: `py -3 10_masurare.py` (sau `python 10_masurare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Proba 7
Abatere: 2.5
Spre zero: -2
In jos: -3
Distanta: 6.5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice abs, int și math.floor pentru -1.2 și +1.2 (în cod scrie 1.2 pentru valoarea pozitivă). Verifică prin rulare; control suplimentar: la -2.0, int și floor trebuie să coincidă. Indiciu: „în jos” nu înseamnă „spre zero”.
2. Modifică datele la dx = 1 și dy = 1. Test: distanța rotunjită la două zecimale e 1.41; la o zecimală e 1.4. Indiciu: rotunjește după calcul, nu înainte.
3. Scrie un program care convertește o temperatură dată ca text valid, calculează abaterea absolută față de 20 °C și afișează abaterea cu round la o zecimală. Teste: "17.25" → 2.8; "20" → 0.0; "21.5" → 1.5. Indiciu: gândește ordinea conversie → diferență → modul → rotunjire.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2010%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2010%20%E2%80%94%20Func%C8%9Bii%20de%20bibliotec%C4%83%3A%20m%C4%83sur%C4%83tori%20%C8%99i%20conversii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F10-functii-de-biblioteca-masuratori-si-conversii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Explică de ce -2.5 trecut prin int și prin math.floor produce întregi diferiți. Dacă răspunsul nu e clar, desenează axa numerelor lângă −3 și −2.

---

[← Lecția 09](../09-functii-din-pasi-in-subprograme/README.md) · [Cuprins](../../README.md) · [Lecția 11 →](../11-colectii-si-evaluare-subprograme/README.md)
