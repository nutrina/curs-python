# Lecția 25 — Atelier: curățarea unei liste de observații

**Săptămâna din planificare:** S26

[← Lecția 24](../24-copii-ordine-si-metode-noi/README.md) · [Cuprins](../../README.md) · [Lecția 26 →](../26-generare-prin-filtrarea-candidatilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai păstrat originalul când ai ordonat date în lecția 24.
Acum îl păstrezi și când alegi doar valorile care trec o verificare.
De exemplu, poți elimina erorile dintr-un raport fără să pierzi notițele inițiale.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Stabilește regula și mută doar ce accepți

Imaginează-ți că treci în registru doar formularele completate corect. Nu arunci formularele originale.
Regula de azi: păstrezi întregii de la `0` la `30`, inclusiv capetele.

- `0 <= x and x <= 30` acceptă `30`, dar respinge `31`.
- Adaugă fiecare valoare acceptată cu `curat.append(x)`. Păstrează și repetițiile.
- Nu șterge din `brut` chiar în bucla care îl parcurge. Pozițiile se mută și poți sări o valoare.

### Ordonează și numără după filtrare

- `sorted(curat)` creează o listă ordonată fără să schimbe ordinea din `curat`.
- `curat.count(18)` numără aparițiile lui `18`. În `[18, 20, 18, 0]` găsește `2`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

`brut` conține temperaturi simulate. `31` și `-1` nu intră în `curat`, iar ambele apariții ale lui `18` rămân.
Compară linia `Curat:` cu `In ordine:`. Ele conțin aceleași valori, dar în altă ordine.

Salvează codul în fișierul text [`25_curatare.py`](exemple/25_curatare.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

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

<!-- sandbox -->

macOS/Linux: `python3 25_curatare.py`. Windows: `py -3 25_curatare.py`.
Dacă în ghid ai folosit `python`, rulează `python 25_curatare.py`.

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

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează lista `curat` după fiecare valoare din test, înainte să rulezi.
   - **Teste:** `[-1, 30, 0, 31]`.
   - **Control:** Ambele capete ale intervalului sunt acceptate.
   - **Indiciu:** Citește semnul `<=` din ambele comparații.

2. Adaugă un mesaj când nicio valoare nu este acceptată. Afișează în continuare lista `brut`.
   - **Teste:** `[-2, 31]` → sursă și mesaj; `[0]` → fără avertizare.
   - **Control:** `curat` conține `0` în al doilea test.
   - **Indiciu:** Verifică lungimea după buclă.

3. Păstrează doar prima apariție a fiecărei valori acceptate.
   - **Teste:** `[5, 5, 2, 5, 31]` → `[5, 2]`; `[-1]` → `[]`.
   - **Control:** Ordinea primei apariții rămâne aceeași.
   - **Indiciu:** Folosește `not in` (lecția 22). Adaugă valoarea numai dacă lipsește din lista nouă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- În ce ordine sunt datele din `curat`? Dar cele afișate prin `sorted(curat)`?
- De ce păstrezi și lista `brut`?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2025%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2025%20%E2%80%94%20Atelier%3A%20cur%C4%83%C8%9Barea%20unei%20liste%20de%20observa%C8%9Bii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F25-atelier-curatarea-unei-liste-de-observatii%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Metode pentru liste (documentația Python, în engleză)](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) — caută `count()`.
- [Liste în Python (Real Python, în engleză)](https://realpython.com/python-list/) — vezi cum parcurgi o listă și cum adaugi valori în alta.
- Dacă parcurgi o listă de `n` valori de `n` ori, faci `n * n` verificări. Scrii `O(n²)`.
- Pentru puține valori posibile, compară cu [lista de frecvențe](../21-frecvente-stochezi-numarul-aparitiilor/README.md).

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 24](../24-copii-ordine-si-metode-noi/README.md) · [Cuprins](../../README.md) · [Lecția 26 →](../26-generare-prin-filtrarea-candidatilor/README.md)
