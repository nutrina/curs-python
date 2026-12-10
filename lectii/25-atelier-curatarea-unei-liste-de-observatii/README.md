# Lecția 25 — Atelier: curățarea unei liste de observații

**Săptămâna din planificare:** S26

[← Lecția 24](../24-copii-ordine-si-metode-noi/README.md) · [Cuprins](../../README.md) · [Lecția 26 →](../26-generare-prin-filtrarea-candidatilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Combini metode asupra listelor și decizi dacă o etapă trebuie să modifice sursa. Reia validarea (cap. 2), append (cap. 23), sortare și copii (cap. 24).

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Când cureți date, precizează regula înainte de a schimba lista.
    - În exemplu, valorile plauzibile sunt între 0 și 30 inclusiv și sunt păstrate cu repetiții.
    - Pentru a păstra ordinea lor cronologică, adaugă datele acceptate într-o listă nouă.
    - Nu șterge elemente dintr-o listă chiar în bucla care vizitează acea listă: pozițiile se mută și poți sări peste elemente.
    - Dacă vrei și ordine de mărime, creează încă o listă prin sorted.
    - Plătești memorie pentru copiile suplimentare, dar poți compara rezultatul cu sursa.

- a.count(x) scanează lista; dacă îl apelezi pentru fiecare valoare dintr-o listă cu n elemente, poți ajunge la O(n²).
    - Dacă valorile au domeniu mic, o listă de frecvențe (cap. 21) poate fi mai potrivită pentru toate numărările.
    - Aici căutăm doar un cod, deci o singură numărare este suficientă.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrezi temperaturi simulate din intervalul cerut. Datele 31 și −1 nu se copiază; repetarea lui 18 se păstrează. Valoarea 31 nu poate afecta clasamentul.

Salvează codul ca [`25_curatare.py`](exemple/25_curatare.py) (vezi cap. 1).

```python
brut = [18, 31, 20, -1, 18, 0]
curat = []
for x in brut:
    if 0 <= x and x <= 30:
        curat.append(x)
print("Sursa:", brut)
print("Curat:", curat)
print("In ordine:", sorted(curat))
print("Aparitii 18:", curat.count(18))
```

macOS/Linux: `python3 25_curatare.py`. Windows: `py -3 25_curatare.py` (sau `python 25_curatare.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Sursa: [18, 31, 20, -1, 18, 0]
Curat: [18, 20, 18, 0]
In ordine: [0, 18, 18, 20]
Aparitii 18: 2
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește lista curat la datele [−1, 30, 0, 31]. Control: ambele valori de la capetele intervalului sunt acceptate. Indiciu: condiția conține două comparații cu egalitate.
2. Adaugă un mesaj când nicio valoare nu este validă, fără a sări peste afișarea sursei. Teste: [−2, 31] → sursă și mesaj; [0] → nicio avertizare, lista curată conține 0. Indiciu: verifică lungimea după buclă.
3. Creează o listă cu valori acceptate distincte, în ordinea primei apariții. Teste: [5, 5, 2, 5, 31] → [5, 2]; [−1] → []. Indiciu: adaugă un test de neapartenență înainte de append. Opțional: explică de ce metoda poate deveni costisitoare pentru o listă mare.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce ordine păstrează lista curat și ce ordine produce sorted? Când ai nevoie de fiecare dintre ele?

---

[← Lecția 24](../24-copii-ordine-si-metode-noi/README.md) · [Cuprins](../../README.md) · [Lecția 26 →](../26-generare-prin-filtrarea-candidatilor/README.md)
