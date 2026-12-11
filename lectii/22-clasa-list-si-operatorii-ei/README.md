# Lecția 22 — Clasa list și operatorii ei

**Săptămâna din planificare:** S23

[← Lecția 21](../21-frecvente-stochezi-numarul-aparitiilor/README.md) · [Cuprins](../../README.md) · [Lecția 23 →](../23-metode-cauti-inserezi-si-stergi/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 21 ai schimbat numere la poziții cunoscute dintr-o listă. Acum unești liste de vizite, le repeți și verifici dacă un cod se află în traseu. Așa poți pregăti un traseu fără să rescrii toate opririle.

**În planificare:** Clasa list din Python. **Competențele unității:** 1.4, 2.4, 3.4, 4.4, 5.4, 6.4.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Schimbă sau citește o poziție

Clasa `list` păstrează elementele în ordine. O listă este **mutabilă**: poți schimba ce conține după ce ai creat-o.

- `a[0] = 8` înlocuiește primul element, dacă există. Nu adaugă un loc nou.
- `a[-1]` citește ultimul element. `a[-2]` îl citește pe penultimul, dacă există.
- Pentru `a = [2, 3]`, `a[-1]` dă `3`, ca atunci când citești lista de la capăt.

### Verifică dacă o valoare apare

- `3 in a` întreabă dacă valoarea `3` apare în `a`.
- `4 not in a` întreabă dacă valoarea `4` lipsește din `a`.
- Aceste întrebări întorc `True` sau `False`, nu poziția valorii.

### Unește, repetă sau compară

- `[2, 3] + [5]` dă `[2, 3, 5]`. Lipești două liste ca două fâșii de hârtie, fără să aduni pe perechi. Lipirea se numește **concatenare**.
- `[2, 3] * 2` dă `[2, 3, 2, 3]`. Repeți traseul în aceeași ordine, nu înmulțești codurile.
- `[2, 3] == [3, 2]` dă `False`. Pentru liste de întregi, trebuie să coincidă lungimea și valoarea din fiecare poziție.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`22_operatori.py`](exemple/22_operatori.py).

```python
luni = [2, 3]
marti = [3, 5]
impreuna = luni + marti
print("Ordine:", impreuna)
print("Ultimul:", impreuna[-1])
print("Are 3:", 3 in impreuna)
print("Lipseste 4:", 4 not in impreuna)
print("Program repetat:", luni * 2)
print("Identice:", luni == marti)
```

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 22_operatori.py` pe macOS/Linux sau `py -3 22_operatori.py` pe Windows.

Codurile identifică parcele. Lipirea păstrează cele două opriri la parcela `3`. Repetarea vizitelor de luni păstrează codurile originale.

Nu tastezi date după pornire. Compară cu:

```text
Ordine: [2, 3, 3, 5]
Ultimul: 5
Are 3: True
Lipseste 4: True
Program repetat: [2, 3, 2, 3]
Identice: False
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului.

1. Prezice rezultatul pentru `[2, 3] == [2, 3, 1]`, apoi rulează expresia într-un `print(...)`.
   - **Control:** `[2, 3] == [3, 2]` dă `False`.
   - **Indiciu:** Compară lungimile înainte de poziții.

2. Pune `8` la poziția `0` din `impreuna`, imediat după lipire. Afișează și `luni`.
   - **Test:** `impreuna` începe cu `8`. `luni` începe tot cu `2`.
   - **Indiciu:** `+` creează o listă nouă.

3. Unește două trasee și repetă rezultatul de două ori. Afișează lista și dacă lipsește `7`.
   - **Teste:** `[1]` și `[7, 2]` → `[1, 7, 2, 1, 7, 2]`, `False`; `[]` și `[]` → `[]`, `True`.
   - **Indiciu:** Repetă traseul unit, nu doar al doilea traseu.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Ce întorc `a[0]`, `0 in a` și `a * 2` când `a = [2, 3]`? Spune care întoarce o listă.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2022%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2022%20%E2%80%94%20Clasa%20list%20%C8%99i%20operatorii%20ei%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F22-clasa-list-si-operatorii-ei%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Operații pe liste](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations): vezi de ce `list()` creează o listă goală, ca `[]`.
- [Liste cu Real Python](https://realpython.com/python-list/): vezi alte exemple de lipire și modificare a listelor.
- Încearcă `[2, 9] < [3, 0]`, apoi `[2, 3] < [2, 3, 1]`. Ordinea se numește **lexicografică**, precum în catalog: prima pereche diferită decide. Dacă o listă coincide cu începutul celeilalte, cea mai scurtă vine prima.
- Pentru liste în interiorul altor liste, repetarea nu copiază listele interioare. Reia ideea când studiezi copiile în lecția 24.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 21](../21-frecvente-stochezi-numarul-aparitiilor/README.md) · [Cuprins](../../README.md) · [Lecția 23 →](../23-metode-cauti-inserezi-si-stergi/README.md)
