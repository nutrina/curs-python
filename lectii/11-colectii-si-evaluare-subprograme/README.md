# Lecția 11 — Colecții și evaluare: subprograme

**Săptămâna din planificare:** S12

[← Lecția 10](../10-functii-de-biblioteca-masuratori-si-conversii/README.md) · [Cuprins](../../README.md) · [Lecția 12 →](../12-obiecte-construiesti-o-data-calendaristica/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecțiile 09–10 ai dat funcțiilor câte o valoare sau câteva valori separate. Acum grupezi măsurători într-o listă, ca să le poți da împreună unei funcții. Exersezi și ce trebuie să facă funcția când nu are nicio măsurătoare.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Pui măsurătorile într-o listă

Imaginează-ți un tabel de măsurători cu o singură coloană. Fiecare rând ocupă un loc, chiar dacă îi repetă valoarea pe cea de sus.

- O **listă** este o colecție ordonată. Scrii valorile între paranteze pătrate, cu virgule: `[12, 14, 14]`.
- O **poziție** este locul ocupat de o valoare. Aici ai trei locuri, nu două. Vei lucra direct cu pozițiile în [lecția 19](../19-liste-ordine-pozitii-si-moduri-de-acces/README.md).
- `[]` este lista goală: nu conține nicio valoare.

### Ceri un rezumat al listei

- `len(valori)` numără câte valori ai. `sum(valori)` le adună.
- `min(valori)` alege cea mai mică valoare. `max(valori)` alege cea mai mare.
- Pentru `[12, 14, 14]`, ai `3` valori, suma `40` și extremele `12` și `14`.
- În Python, `/` împarte: `10 / 2` dă `5.0`. Ca să calculezi o medie, împarți suma la numărul de valori, dacă lista nu e goală.

### Stabilești ce face funcția la lista goală

Înainte să scrii funcția, notează ce primește și ce întoarce. De exemplu, `sumar()` primește o listă de numere și întoarce un text. Dacă lista e goală, întoarce `Fara masuratori`.

Verifică lista goală înainte să calculezi media sau să cauți extremele. Nu poți împărți la zero și nu ai nicio valoare de ales.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Exemplul descrie câteva măsurători imaginare. Funcția `sumar()` întoarce fie totalul și numărul valorilor, fie un mesaj. Pentru lista goală, primul `return` oprește apelul înainte de calculul totalului.

Salvează codul ca [`11_sumar.py`](exemple/11_sumar.py). Extremele sunt afișate separat, numai pentru datele din `masuratori`. Exemplul nu rezolvă sarcinile de evaluare.

```python
def sumar(valori):
    if len(valori) == 0:
        return "Fara masuratori"
    return "Total: " + str(sum(valori)) + ", n: " + str(len(valori))

masuratori = [12, 14, 14]
print(sumar(masuratori))
print("Extreme:", min(masuratori), max(masuratori))
print(sumar([]))
```

<!-- sandbox -->

- **macOS/Linux:** `python3 11_sumar.py`
- **Windows:** `py -3 11_sumar.py`. Dacă în ghid ai verificat comanda `python`, folosește `python 11_sumar.py`.

**Probă 1** — nu tastezi date după ce pornești programul.

Rezultat în terminal:

```text
Total: 40, n: 3
Extreme: 12 14
Fara masuratori
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### 1. Urmărește diferența dintre extreme

Pentru lista `[5, 2, 5]`, urmărește calculul `max(valori) - min(valori)`.

- **Control:** Pentru `[7]`, diferența este `0`.
- **Indiciu:** Notează întâi rezultatul fiecărui apel, apoi fă scăderea.

### 2. Repară calculul mediei

Scrie o funcție cu `sum(valori) / len(valori)`. Adaugă verificarea care tratează lista goală fără să împartă la `0`.

- **Teste:** `[]` → `Fara masuratori`; `[4, 6]` → `5.0`; `[8]` → `8.0`.
- **Indiciu:** Pentru lista goală, un `return` înainte de împărțire încheie apelul.

### 3. Găsește abaterea cea mai mare

Scrie `abatere_cea_mai_mare(valori, tinta)`. Întoarce distanța maximă față de țintă, rotunjită la o zecimală. Verifică întâi lista goală.

- **Teste:** La ținta `20`, `[18.5, 20, 21]` → `1.5`; `[23, 24]` → `4`; `[]` → `Fara masuratori`.
- **Indiciu:** Compară distanțele celor două extreme. Amintește-ți ce face `abs()`.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți arăta antetul și valorile date fiecărei funcții? Compară rezultatele observate cu cele așteptate. De ce e important ca testul pentru `[]` să vină înainte de calcul?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Opțional, în afara orei. Nu se evaluează. Resursele de mai jos sunt în engleză.

- [Funcții gata făcute — Real Python](https://realpython.com/python-built-in-functions/): recitește despre `sum()`, `min()` și `max()`.

Într-un fișier separat, `min([])` dă `ValueError`, fiindcă lista nu are niciun candidat. Experimentează separat ca să poți păstra exemplul de antrenament neschimbat.

---

[← Lecția 10](../10-functii-de-biblioteca-masuratori-si-conversii/README.md) · [Cuprins](../../README.md) · [Lecția 12 →](../12-obiecte-construiesti-o-data-calendaristica/README.md)
