# Lecția 24 — Copii, ordine și metode noi

**Săptămâna din planificare:** S25

[← Lecția 23](../23-metode-cauti-inserezi-si-stergi/README.md) · [Cuprins](../../README.md) · [Lecția 25 →](../25-atelier-curatarea-unei-liste-de-observatii/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

La lecția 23 ai schimbat o listă direct, de exemplu cu `append()`.
Acum vei ordona o copie de la mic la mare.
Astfel, poți compara măsurătorile fără să pierzi ordinea în care le-ai notat.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Două nume, același sertar

Imaginează-ți un sertar cu două etichete. Oricare etichetă alegi, deschizi același sertar.
La fel, `b = a` dă listei un al doilea nume. Nu creează o listă nouă.

- Dacă `a = [3, 1]` și scrii `b = a`, atunci `b[0] = 9` schimbă și ce vezi prin `a`.
- Dacă scrii în schimb `b = a.copy()`, obții altă listă, ca o fotocopie.
- Încearcă din nou cu `a = [3, 1]`. După copiere, `b[0] = 9` lasă `a` neschimbată.

### Două moduri de a ordona

- `b.sort()` schimbă lista `b` pe loc și întoarce `None`, la fel ca `b.append(9)`.
- `sorted(a)` întoarce o listă nouă, ordonată. Imaginează-ți că pui foaia în ordine direct sau lucrezi pe altă foaie.
- Pentru `a = [3, 1]`, `sorted(a)` dă `[1, 3]`, iar `a` rămâne `[3, 1]`.

### Șterge o apariție după valoare

- Dacă `b = [7, 2, 7]`, atunci `b.remove(7)` lasă `[2, 7]`.
- E ca atunci când tai primul `7` găsit pe o foaie, nu al șaptelea rând.
- Dacă valoarea lipsește, Python semnalează `ValueError`: valoarea dată nu poate fi folosită aici.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

`masuratori` păstrează ordinea notării. `ordonate` pornește ca o copie și se sortează separat.
La final, `ordonate.remove(7)` șterge doar primul `7` din copie.

Salvează codul în fișierul text [`24_copie.py`](exemple/24_copie.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
masuratori = [7, 2, 7, 4]
ordonate = masuratori.copy()
ordonate.sort()
print("Cronologic:", masuratori)
print("Crescator:", ordonate)
ordonate.remove(7)
print("Fara primul 7:", ordonate)
```

<!-- sandbox -->

macOS/Linux: `python3 24_copie.py`. Windows: `py -3 24_copie.py`.
Dacă în ghid ai folosit `python`, rulează `python 24_copie.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Cronologic: [7, 2, 7, 4]
Crescator: [2, 4, 7, 7]
Fara primul 7: [2, 4, 7]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Prezice ce se întâmplă cu `a` și `b` după `b = a` și `b[0] = 9`.
   - **Teste:** Pornește cu `a = [3, 1, 2]`.
   - **Control:** Compară cele două liste după modificare.
   - **Indiciu:** Numără sertarele, nu etichetele.

2. Într-o copie a programului, înlocuiește `masuratori.copy()` cu `masuratori`. Rulează și repară.
   - **Teste:** Folosește datele din exemplu.
   - **Control:** După reparație, linia `Cronologic:` trebuie să arate `[7, 2, 7, 4]`.
   - **Indiciu:** Verifică ce listă modifică `ordonate.sort()`.

3. Afișează cele mai mari două valori ale unei liste fără să o schimbi. Dacă are sub două valori, afișează un mesaj.
   - **Teste:** `[4, 9, 9, 1]` → `9` și `9`; `[4]` → mesaj.
   - **Control:** Lista inițială rămâne neschimbată.
   - **Indiciu:** Verifică lungimea. Caută apoi la capătul listei ordonate.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Poți explica de ce `b = a` nu e o copie?
- Cum obții o listă ordonată fără să pierzi ordinea notării?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2024%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2024%20%E2%80%94%20Copii%2C%20ordine%20%C8%99i%20metode%20noi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F24-copii-ordine-si-metode-noi%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Metode pentru liste (documentația Python, în engleză)](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) — caută `copy()`, `remove()` și `reverse()`.
- [Liste în Python (Real Python, în engleză)](https://realpython.com/python-list/) — vezi exemple de copiere și ordonare.
- Încearcă `b.reverse()` pe `[3, 1, 2]`. Inversează pozițiile, nu sortează. `sorted(b, reverse=True)` cere în schimb sortare descrescătoare.
- În `reverse=True`, numești opțiunea `reverse`: acesta este un argument numit. Pentru alte opțiuni, încearcă `python3 -m pydoc list` sau `py -3 -m pydoc list`.
- `copy()` creează o copie superficială: se copiază lista de afară, nu listele din ea. După `a = [[1]]` și `b = a.copy()`, schimbă `b[0][0]` și verifică `a`.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 23](../23-metode-cauti-inserezi-si-stergi/README.md) · [Cuprins](../../README.md) · [Lecția 25 →](../25-atelier-curatarea-unei-liste-de-observatii/README.md)
