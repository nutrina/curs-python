# Lecția 26 — Generare prin filtrarea candidaților

**Săptămâna din planificare:** S27

[← Lecția 25](../25-atelier-curatarea-unei-liste-de-observatii/README.md) · [Cuprins](../../README.md) · [Lecția 27 →](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Generezi în ordine toate valorile care îndeplinesc o proprietate. Reia %, range și append din cap. 3–5 și 23.

**În planificare:** Metode de generare sistematică a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Mai întâi stabilește domeniul candidaților, apoi condiția, apoi modul în care aduni rezultatele. range(1, limita + 1) include limita, nu 0.
    - Când scanezi în ordine crescătoare și adaugi fiecare candidat cel mult o dată, nu e nevoie să sortezi și nu creezi duplicate.
    - Pentru a genera toate valorile sub condiția „multiplu de 4, dar nu de 3”, verifici atât acceptarea de către 4, cât și respingerea de către 3.

- Separă două moduri de generare: încerci fiecare întreg din interval și îl filtrezi, sau pornești direct de la multiplii lui 4. range(start, stop, pas) sare cu pas la fiecare iterație, fără a include stop.
    - Un pas pozitiv de 4 de la 4 produce doar multipli pozitivi ai lui 4.
    - Ambele metode trebuie să dea aceleași valori; a doua încearcă mai puțini candidați (în acest exemplu ambele au ordin liniar în limită).

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Cauți puncte de control pe o riglă lungă de 20 cm. Vrei marcajele din 4 în 4 cm, fără cele aliniate cu marcajele din 3 în 3 cm. La 12, a doua condiție e falsă și nu adaugi nimic.

Salvează codul ca [`26_marcaje.py`](exemple/26_marcaje.py) (vezi cap. 1).

```python
limita = 20
marcaje = []
for x in range(1, limita + 1):
    if x % 4 == 0 and x % 3 != 0:
        marcaje.append(x)
print("Marcaje:", marcaje)
```

macOS/Linux: `python3 26_marcaje.py`. Windows: `py -3 26_marcaje.py` (sau `python 26_marcaje.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Marcaje: [4, 8, 16, 20]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Pentru limita 13, enumeră candidații de forma 4 × k și notează care sunt acceptați. Control: 12 nu apare. Indiciu: nu confunda restul 0 cu restul diferit de 0.
2. Schimbă bucla să viziteze doar multipli ai lui 4 prin pas și elimină testul devenit redundant. Teste: limita 20 → [4, 8, 16, 20]; limita 3 → []. Indiciu: pornește de la primul multiplu pozitiv.
3. Generează toate numerele pozitive până la limită, multipli de 5 care au ultima cifră 5. Teste: 29 → [5, 15, 25]; 4 → []; 5 → [5]. Indiciu: ia ultima cifră ca în cap. 4. Opțional: găsește un pas care generează direct numai valorile bune.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2026%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2026%20%E2%80%94%20Generare%20prin%20filtrarea%20candida%C8%9Bilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F26-generare-prin-filtrarea-candidatilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

De ce e importantă limita superioară a lui range dacă ultima valoare posibilă este chiar un marcaj eligibil?

---

[← Lecția 25](../25-atelier-curatarea-unei-liste-de-observatii/README.md) · [Cuprins](../../README.md) · [Lecția 27 →](../27-generare-dintr-o-formula-pozitii-la-cadere/README.md)
