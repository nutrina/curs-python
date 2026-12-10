# Lecția 34 — Consolidare: proiect în echipă și predarea testelor

**Săptămâna din planificare:** S36

[← Lecția 33](../33-consolidare-proiect-individual-de-masuratori/README.md) · [Cuprins](../../README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Integrezi generarea de date, frecvențele, sortarea și funcțiile într-un mini-proiect verificabil. Reia cap. 9, 21, 28 și 30. Poți lucra și singur, jucând pe rând rolurile de constructor și verificator.

**În planificare:** Recapitulare și sistematizare. **Competențele unității:** 6.1, 6.2, 6.3, 6.4, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- În echipă, conveniți înainte de cod asupra contractelor: ce produce generatorul, ce domeniu așteaptă modulul de frecvențe și în ce ordine se afișează rezultatele.
    - Exemplul are două module logice în același fișier: generatorul folosește o regulă recurentă pentru a produce coduri de la 0 la 4; modulul al doilea sortează acele coduri din frecvențe.
    - Numărul valorilor cerute este un întreg n ≥ 0 și poate fi 0.
    - Partea principală are rolul de a chema funcțiile și de a prezenta datele.

- Un coleg scrie modulul de generare, altul proiectează testele pentru sortare folosind și liste date direct.
    - Schimbați rolurile la un test de integrare: comparați rezultatele și verificați că numărul de elemente e păstrat.
    - Nu presupuneți că integrarea funcționează doar fiindcă fiecare modul are un test simplu.
    - Când un test eșuează, notează comanda, intrarea, rezultatul așteptat și cel observat, apoi izolează funcția care primește primele date greșite.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi coduri simulate, nu un fenomen măsurat. Începi cu starea 1; adaugi starea curentă și o actualizezi cu restul lui (2 × stare + 1) la 5. Primele stări sunt 1, 3, 2, 0 și apoi regula se repetă. Sortarea schimbă ordinea, dar nu numărul aparițiilor. Pentru 0 observații, ambele liste afișate sunt goale.

Salvează codul ca [`34_proiect.py`](exemple/34_proiect.py) (vezi cap. 1).

```python
def genereaza(n):
    stare = 1
    date = []
    for i in range(0, n):
        date.append(stare)
        stare = (2 * stare + 1) % 5
    return date

def ordoneaza_coduri(date):
    frecvente = [0] * 5
    for cod in date:
        frecvente[cod] = frecvente[cod] + 1
    rezultat = []
    for cod in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[cod]):
            rezultat.append(cod)
    return rezultat

date = genereaza(6)
print("Generate:", date)
print("Ordonate:", ordoneaza_coduri(date))
print("Pentru zero:", ordoneaza_coduri(genereaza(0)))
```

macOS/Linux: `python3 34_proiect.py`. Windows: `py -3 34_proiect.py` (sau `python 34_proiect.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Generate: [1, 3, 2, 0, 1, 3]
Ordonate: [0, 1, 1, 2, 3, 3]
Pentru zero: []
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice starea după fiecare dintre primele patru actualizări și distribuția pentru primele patru coduri. Control: n = 1 produce [1] înainte și după sortare. Indiciu: adaugi starea veche înainte de a o schimba.
2. Schimbă formula să folosească restul la 6, fără a lăsa sortarea incompatibilă. Teste: pentru 3 termeni se generează [1, 3, 1], iar sortarea dă [1, 1, 3]; verifică separat sortarea lui [5, 0] → [0, 5]. Indiciu: un test cu date generate nu atinge neapărat toate codurile posibile.
3. Predați o versiune care compară distribuțiile din două rulări cu număr diferit de termeni. Afișați pentru fiecare cod numărul aparițiilor din prima și a doua rulare. Teste pentru regula inițială: pentru n = 0 și n = 1, codul 1 are perechea de frecvențe (0, 1), orice alt cod are (0, 0); pentru n = 4 și n = 4, perechile sunt toate formate din valori egale. Indiciu: extrageți numărarea într-o funcție care întoarce lista de frecvențe. Opțional: exportați raportul sau descrieți un buton care l-ar afișa.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aveți un test pe generator, un test cu date directe pentru sortare și un test de integrare? Explicați ce ați repara mai întâi dacă totalul codurilor generate ar fi mai mic decât n.

---

[← Lecția 33](../33-consolidare-proiect-individual-de-masuratori/README.md) · [Cuprins](../../README.md)
