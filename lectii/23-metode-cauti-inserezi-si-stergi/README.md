# Lecția 23 — Metode: cauți, inserezi și ștergi

**Săptămâna din planificare:** S24

[← Lecția 22](../22-clasa-list-si-operatorii-ei/README.md) · [Cuprins](../../README.md) · [Lecția 24 →](../24-copii-ordine-si-metode-noi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 22 ai verificat dacă o valoare apare în listă. Acum afli unde apare, de câte ori apare și cum o poți scoate. Poți corecta astfel o listă de coduri pentru observațiile de teren.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Caută după valoare

O **metodă** este o acțiune oferită de un obiect, ca în lecția 12. Pentru exemplele mici, pornește de la `a = [8, 4, 8]`.

- `a.index(8)` dă indexul primei apariții: `0`. Verifică mai întâi cu `8 in a`: dacă valoarea lipsește, metoda dă `ValueError`.
- `a.count(8)` numără toate aparițiile și dă `2`. Pentru o valoare absentă, întoarce `0`.

### Schimbă lista

Imaginează-ți un rând de oameni. Dacă cineva intră sau iese, cei din spate își schimbă pozițiile.

- `a.insert(1, 6)` pune `6` chiar înaintea poziției `1`. Lista devine `[8, 6, 4, 8]`.
- `a.append(9)` pune `9` la final. Dacă pornești de la `[8, 6, 4, 8]`, obții `[8, 6, 4, 8, 9]`.
- `a.pop(2)` scoate elementul de la indexul `2` și îl întoarce. Din `[8, 6, 4, 8, 9]` scoate valoarea `4`.
- `a.pop()` scoate ultimul element dacă lista nu e goală. Dacă poziția nu există, `.pop(...)` dă `IndexError`.

### Nu înlocui lista cu rezultatul metodei

- `.append(...)` și `.insert(...)` schimbă lista pe loc. Ele întorc `None`, adică nu întorc o valoare utilă, ca în lecția 9.
- Dacă scrii `a = a.append(9)`, `a` nu mai arată spre listă. Acum arată spre `None`.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`23_coada.py`](exemple/23_coada.py).

```python
coduri = [8, 4, 8]
if 8 in coduri:
    print("Primul 8:", coduri.index(8))
print("Aparitii 8:", coduri.count(8))
coduri.insert(1, 6)
coduri.append(9)
scos = coduri.pop(2)
print("Scos:", scos)
print("Ramas:", coduri)
```

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 23_coada.py` pe macOS/Linux sau `py -3 23_coada.py` pe Windows.

`coduri` este o listă de observații. După inserarea lui `6`, codul `4` trece de la indexul `1` la `2`. Programul scoate acel cod, nu primul din listă.

Nu tastezi date după pornire. Compară rezultatul:

```text
Primul 8: 0
Aparitii 8: 2
Scos: 4
Ramas: [8, 6, 8, 9]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului.

1. Desenează lista după fiecare modificare. Notează de fiecare dată indicii la care apare `8`.
   - **Control:** După `coduri.append(9)`, `9` este ultimul.
   - **Indiciu:** Uită-te din nou la poziții imediat după inserare.

2. Înlocuiește `coduri.append(9)` cu `coduri = coduri.append(9)`. Rulează, notează eroarea și repară.
   - **Test:** La final rămâne `[8, 6, 8, 9]`.
   - **Indiciu:** Separă schimbarea listei de valoarea returnată.

3. Scoate numai primul cod `5`, dacă există. Afișează ce rămâne și de câte ori mai apare `5`.
   - **Teste:** `[1, 5, 2, 5]` → `[1, 2, 5]` și `1`; `[1, 2]` → `[1, 2]` și `0`.
   - **Indiciu:** Verifică prezența înainte să cauți poziția.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În `a.pop(2)`, `2` este valoarea sau indexul? Dar în `a.index(2)`? Dă un exemplu în care valorile și pozițiile diferă.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Metode pentru liste](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists): caută `.remove()` și compară eliminarea după valoare cu eliminarea după poziție.
- [Liste cu Real Python](https://realpython.com/python-list/): compară metodele care adaugă și cele care scot elemente.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 22](../22-clasa-list-si-operatorii-ei/README.md) · [Cuprins](../../README.md) · [Lecția 24 →](../24-copii-ordine-si-metode-noi/README.md)
