# Lecția 34 — Consolidare: proiect individual în două roluri

**Săptămâna din planificare:** S36

[← Lecția 33](../33-consolidare-proiect-individual-de-masuratori/README.md) · [Cuprins](../../README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 33 ai separat citirea măsurătorilor de calcul și afișare.
Acum construiești singur un program care produce și ordonează coduri simulate pentru un test de laborator.
Lucrezi mai întâi ca **constructor**. Treci apoi în rolul de **verificator** și încerci să găsești greșeli.

**În planificare:** Recapitulare și sistematizare. **Competențele unității:** 6.1, 6.2, 6.3, 6.4, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Constructor: scrie ce primește și ce întoarce fiecare funcție

Aceste promisiuni se numesc **contracte**, ca etichetele de pe două cutii pe care le conectezi. A doua cutie trebuie să accepte ce iese din prima.

- `genereaza(n)` primește un întreg nenegativ și întoarce o listă de `n` coduri între `0` și `4`.
- `ordoneaza_coduri(date)` primește o listă cu astfel de coduri și întoarce o listă ordonată.
- Fiecare funcție este o parte cu o sarcină clară. O astfel de parte este numită și **modul logic**, chiar în același fișier.

### Constructor: leagă două mecanisme cunoscute

- Starea este codul pe care îl ai acum. Începi cu `stare = 1` și o adaugi înainte de fiecare actualizare (lecția 28).
- Imaginează-ți o roată cu cinci poziții. `(2 * stare + 1) % 5` păstrează restul după împărțirea la `5` și te readuce pe roată.
- De exemplu, din `stare = 3` obții `7 % 5`, adică `2`.
- La ordonare, gândește-te la cinci cutii cu jetoane. Numeri jetoanele din fiecare și refaci lista în ordinea cutiilor (lecția 30).

### Verificator: încearcă separat, apoi împreună

- Verifică mai întâi generatorul. Pentru `n = 1`, trebuie să obții `[1]`.
- Încearcă ordonarea cu date scrise de tine. De exemplu, `ordoneaza_coduri([4, 1, 4])` trebuie să dea `[1, 4, 4]`.
- Un **test de integrare** trece ieșirea primei funcții ca intrare pentru a doua. Îți spune dacă cele două părți lucrează corect împreună.
- Pentru `ordoneaza_coduri(genereaza(0))`, așteaptă `[]`.
- Dacă găsești o diferență, notează comanda și intrarea. Scrie alături rezultatul așteptat și pe cel observat.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Cu șase observații, `genereaza(6)` repetă unele coduri. `ordoneaza_coduri(date)` schimbă ordinea fără să piardă apariții.
Ultima linie verifică ambele funcții împreună pentru zero observații. Programul nu măsoară un fenomen real.

Salvează codul în fișierul text [`34_proiect.py`](exemple/34_proiect.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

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

<!-- sandbox -->

macOS/Linux: `python3 34_proiect.py`. Windows: `py -3 34_proiect.py`.
Dacă în ghid ai folosit `python`, rulează `python 34_proiect.py`.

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

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Ca verificator, notează primele patru coduri și ce stare urmează după fiecare.
   - **Teste:** Pornește de la `stare = 1`.
   - **Control:** Pentru `n = 1`, ambele funcții dau `[1]` când le folosești pe rând.
   - **Indiciu:** Adaugi codul vechi înainte să actualizezi starea.

2. Ca constructor, schimbă regula să folosească restul la `6`. Adaptează apoi ordonarea pentru toate codurile posibile.
   - **Teste:** `genereaza(3)` → `[1, 3, 1]`; ordonarea lor → `[1, 1, 3]`.
   - **Control:** În rolul de verificator, testează și `ordoneaza_coduri([5, 0])` → `[0, 5]`.
   - **Indiciu:** Generatorul nu ajunge neapărat la toate codurile acceptate.

3. Ca verificator, adaugă un test de integrare pentru o singură rulare și notează ce ai obținut.
   - **Teste:** Revino la regula inițială. Pentru `n = 3`, așteaptă `[1, 3, 2]`, apoi `[1, 2, 3]`.
   - **Control:** Compară și numărul de valori înainte și după ordonare.
   - **Indiciu:** Poți modifica argumentul din `genereaza(6)` într-o copie.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20%C3%AEn%20echip%C4%83%20%C8%99i%20predarea%20testelor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Ai verificat generatorul, ordonarea și legătura dintre ele?
- Dacă lista generată este mai scurtă decât `n`, ce funcție verifici întâi? Notează testele lângă program.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2034%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2034%20%E2%80%94%20Consolidare%3A%20proiect%20individual%20%C3%AEn%20dou%C4%83%20roluri%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F34-consolidare-proiect-in-echipa-si-predarea-testelor%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Explorarea datelor cu pandas (Real Python, în engleză)](https://realpython.com/pandas-python-explore-dataset/) — vezi cum poți organiza datele în tabele.
- [Grafice cu Matplotlib (Real Python, în engleză)](https://realpython.com/python-matplotlib-guide/) — explorează cum se construiește un grafic.
- [Grafice cu Matplotlib (documentația Matplotlib, în engleză)](https://matplotlib.org/stable/tutorials/pyplot.html) — vezi cum poți desena un grafic dintr-o listă.
- [Google Colab (în engleză)](https://colab.research.google.com/) — un caiet Python online, bun pentru proiecte cu date, NumPy, pandas și grafice. Cere un cont Google; folosește contul școlii, dacă ai unul.

**Proiect opțional: compară două rulări.** Revino la regula inițială. Afișează, pentru fiecare cod, perechea numerelor de apariții din cele două rulări.

- **Teste:** Pentru `n = 0` și `n = 1`, codul `1` dă `(0, 1)`. Toate celelalte dau `(0, 0)`.
- **Control:** Pentru două rulări cu `n = 4`, numerele din fiecare pereche coincid.
- **Indiciu:** Extrage numărarea într-o funcție care întoarce lista de frecvențe.
- **Opțional:** Scrie raportul într-un fișier (lecția 17) sau imaginează-ți ce buton l-ar afișa (lecția 14).

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 33](../33-consolidare-proiect-individual-de-masuratori/README.md) · [Cuprins](../../README.md)
