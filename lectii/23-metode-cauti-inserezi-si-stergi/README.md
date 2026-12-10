# Lecția 23 — Metode: cauți, inserezi și ștergi

**Săptămâna din planificare:** S24

[← Lecția 22](../22-clasa-list-si-operatorii-ei/README.md) · [Cuprins](../../README.md) · [Lecția 24 →](../24-copii-ordine-si-metode-noi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modifici o listă de sarcini fără să confunzi valoarea cu poziția. Reia membrii și apelurile din cap. 12 și indexarea din cap. 22.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- a.index(valoare) întoarce indexul primei apariții; dacă valoarea lipsește, produce ValueError.
    - Verifică întâi cu in dacă nu ești sigur. a.count(valoare) numără toate aparițiile (0 dacă nu găsește). a.append(valoare) pune un element la final. a.insert(i, valoare) inserează înaintea poziției i; pozițiile următoare se mută spre dreapta. a.pop(i) elimină elementul de la indexul i și îl întoarce; pozițiile următoare se mută la stânga.
    - Nu apela pop cu index nevalid; a.pop() fără argument scoate ultimul element dintr-o listă nevidă.

- append și insert modifică lista, dar întorc None.
    - Dacă scrii a = a.append(...), numele a ajunge să desemneze None, nu lista.
    - După o inserare sau ștergere, verifică indexul înainte de a reutiliza una dintre pozițiile notate anterior.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ai o coadă de observații reprezentate prin coduri. Inițial, prima apariție a lui 8 are indexul 0. După inserarea lui 6 la 1, valoarea 4, care era la indexul 1, ajunge la 2. Acolo o scoatem și o raportăm.

Salvează codul ca [`23_coada.py`](exemple/23_coada.py) (vezi cap. 1).

```python
coada = [8, 4, 8]
if 8 in coada:
    print("Primul 8:", coada.index(8))
print("Aparitii 8:", coada.count(8))
coada.insert(1, 6)
coada.append(9)
scos = coada.pop(2)
print("Scos:", scos)
print("Ramas:", coada)
```

macOS/Linux: `python3 23_coada.py`. Windows: `py -3 23_coada.py` (sau `python 23_coada.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Primul 8: 0
Aparitii 8: 2
Scos: 4
Ramas: [8, 6, 8, 9]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Desenează coada după fiecare modificare, notând indexul fiecărui 8. Control: după append, 9 este ultimul. Indiciu: recalculează pozițiile imediat după insert.
2. Într-o copie înlocuiește coada.append(9) cu coada = coada.append(9). Notează eroarea la pop, apoi repară. Test: rămâne [8, 6, 8, 9]. Indiciu: separă efectul asupra listei de valoarea returnată.
3. Construiește un program care scoate numai primul cod 5 dacă există și apoi afișează câte coduri 5 au rămas. Teste: [1, 5, 2, 5] → [1, 2, 5], 1; [1, 2] → aceeași listă, 0. Indiciu: găsește poziția doar după verificarea prezenței.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2023%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2023%20%E2%80%94%20Metode%3A%20cau%C8%9Bi%2C%20inserezi%20%C8%99i%20%C8%99tergi%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F23-metode-cauti-inserezi-si-stergi%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Dacă a.pop(2) e valid, 2 este valoare sau index? Ce întoarce index(2) atunci când valoarea 2 există?

---

[← Lecția 22](../22-clasa-list-si-operatorii-ei/README.md) · [Cuprins](../../README.md) · [Lecția 24 →](../24-copii-ordine-si-metode-noi/README.md)
