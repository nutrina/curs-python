# Lecția 09 — Funcții: din pași în subprograme

**Săptămâna din planificare:** S10

[← Lecția 08](../08-evaluare-numere-si-alegerea-testelor/README.md) · [Cuprins](../../README.md) · [Lecția 10 →](../10-functii-de-biblioteca-masuratori-si-conversii/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Definești și apelezi o funcție proprie. Deosebești ce intră, ce se întâmplă local și ce se întoarce. Reia variabilele și blocurile din cap. 1–2.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Un subprogram grupează instrucțiuni care pot fi refolosite.
    - În Python definim o funcție cu def.
    - În antetul def mililitri(pe_pahar, pahare):, cele două nume dintre paranteze sunt parametri; corpul are 4 spații de retragere.
    - Definirea nu execută corpul.
    - Un apel precum mililitri(250, 3) pornește corpul cu argumentele 250 și 3 legate de parametri în ordinea scrisă.

- total din corp este local: nu există în afara apelului.
    - Numele atribuite în afara funcțiilor sunt globale la nivelul acestui fișier.
    - Funcțiile pot citi nume globale, dar e mai ușor să le testezi când primesc datele prin parametri.
    - Dacă atribui unui nume în corp, el e în mod obișnuit local; nu schimba globale prin funcții în acest curs.
    - Parametrii sunt și ei locali fiecărui apel.

- return transmite valoarea înapoi și încheie apelul.
    - Apelantul decide ce face cu rezultatul. print doar afișează; nu transmite acea valoare apelantului (rezultatul său este None, adică lipsa unei valori utile).
    - O funcție fără return explicit întoarce None.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Programul modelează porții de apă. La primul apel funcția calculează 750; dimineata îl reține. La al doilea apel total este calculat din noii parametri și nu afectează dimineata. La final poți aduna ambele rezultate tocmai pentru că au fost returnate, nu doar afișate.

Salvează codul ca [`09_portii.py`](exemple/09_portii.py) (vezi cap. 1).

```python
def mililitri(pe_pahar, pahare):
    total = pe_pahar * pahare
    return total

dimineata = mililitri(250, 3)
seara = mililitri(200, 2)
print("Dimineata:", dimineata)
print("Seara:", seara)
print("Total:", dimineata + seara)
```

macOS/Linux: `python3 09_portii.py`. Windows: `py -3 09_portii.py` (sau `python 09_portii.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Dimineata: 750
Seara: 400
Total: 1150
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește apelul mililitri(125, 4) pe hârtie: numește parametrii, totalul local și valoarea returnată. Control: dacă al doilea argument devine 0, rezultatul este 0. Indiciu: potrivește întâi pozițiile argumentelor.
2. Într-o copie, înlocuiește return total cu print(total). Rulează și explică de ce apare None la afișarea dimineata și de ce adunarea eșuează. Repară până obții iar 1150. Indiciu: urmărește ce primește atribuirea din apel.
3. Scrie o funcție care întoarce distanța parcursă la mai multe ture, în metri; folosește rezultatele a două apeluri pentru distanța totală. Teste: (400, 3) → 1200, (200, 4) → 800, iar împreună → 2000. Indiciu: funcția calculează, apelantul afișează.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2009%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2009%20%E2%80%94%20Func%C8%9Bii%3A%20din%20pa%C8%99i%20%C3%AEn%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F09-functii-din-pasi-in-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă redenumești total doar în interiorul funcției (atât atribuirea, cât și return), se schimbă ieșirea? Poți explica fără să invoci variabile globale?

---

[← Lecția 08](../08-evaluare-numere-si-alegerea-testelor/README.md) · [Cuprins](../../README.md) · [Lecția 10 →](../10-functii-de-biblioteca-masuratori-si-conversii/README.md)
