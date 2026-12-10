# Lecția 22 — Clasa list și operatorii ei

**Săptămâna din planificare:** S23

[← Lecția 21](../21-frecvente-stochezi-numarul-aparitiilor/README.md) · [Cuprins](../../README.md) · [Lecția 23 →](../23-metode-cauti-inserezi-si-stergi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești indexare, apartenență, concatenare, multiplicare și comparație. Reia modelul conceptual din cap. 19 și obiectele din cap. 12.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Clasa predefinită list păstrează elementele în ordine și permite modificări. [] și list() creează liste goale.
    - Pentru o listă nevidă, a[-1] este ultimul element, a[-2] penultimul dacă există. a[i] = valoare schimbă o poziție existentă, nu adaugă una nouă. x in a întreabă dacă valoarea apare măcar o dată; x not in a este neapartenența.
    - Rezultatele sunt True/False.

- a + b creează o listă nouă cu elementele din a urmate de b; nu adună pe perechi. a * 2 repetă elementele în aceeași ordine într-o listă nouă.
    - Cu liste de întregi, a == b verifică aceeași lungime și aceleași valori în aceleași poziții.
    - Comparația < este lexicografică: prima pereche diferită decide; dacă una este începutul celeilalte, cea mai scurtă vine prima. [2, 9] < [3, 0] este True chiar dacă 9 > 0.
    - Azi folosim numai elemente întregi; repetarea listelor care conțin alte liste nu copiază acele obiecte.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Codurile identifică parcele, nu cantități de adunat. La concatenare rămân două apariții distincte ale lui 3. Compararea listelor vizitează primul element; nu compară totalurile.

Salvează codul ca [`22_operatori.py`](exemple/22_operatori.py) (vezi cap. 1).

```python
luni = [2, 3]
marti = [3, 5]
impreuna = luni + marti
print("Ordine:", impreuna)
print("Ultimul:", impreuna[-1])
print("Are 3:", 3 in impreuna)
print("Lipseste 4:", 4 not in impreuna)
print("Program repetat:", luni * 2)
print("Luni precede marti:", luni < marti)
print("Identice:", luni == marti)
```

macOS/Linux: `python3 22_operatori.py`. Windows: `py -3 22_operatori.py` (sau `python 22_operatori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Ordine: [2, 3, 3, 5]
Ultimul: 5
Are 3: True
Lipseste 4: True
Program repetat: [2, 3, 2, 3]
Luni precede marti: True
Identice: False
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Prezice comparațiile == și < între [2, 3] și [2, 3, 1], apoi rulează. Control suplimentar: [2, 3] == [3, 2] este False. Indiciu: contează ordinea, nu numai valorile prezente.
2. Schimbă unul dintre coduri în lista impreuna prin indexare și verifică dacă listele inițiale de întregi s-au schimbat. Test: după atribuirea 8 la indexul 0, impreuna începe cu 8, iar luni începe tot cu 2. Indiciu: + a creat altă listă.
3. Construiește o listă de patrulare care repetă două trasee concatenate de două ori. Afișează dacă lipsește codul 7, fără să tipărești o valoare dintr-o listă goală. Teste: [1] și [7, 2] → [1, 7, 2, 1, 7, 2], lipsă False; [] și [] → [], lipsă True. Indiciu: repetă rezultatul concatenării, nu doar ultimul traseu.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Diferențiază a[0], 0 in a și a * 2. Care dintre ele întoarce un răspuns adevărat/fals, nu un element sau o listă?

---

[← Lecția 21](../21-frecvente-stochezi-numarul-aparitiilor/README.md) · [Cuprins](../../README.md) · [Lecția 23 →](../23-metode-cauti-inserezi-si-stergi/README.md)
