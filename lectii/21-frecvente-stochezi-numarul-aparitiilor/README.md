# Lecția 21 — Frecvențe: stochezi numărul aparițiilor

**Săptămâna din planificare:** S22

[← Lecția 20](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md) · [Cuprins](../../README.md) · [Lecția 22 →](../22-clasa-list-si-operatorii-ei/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 20 ai păstrat doar suma și maximul. Acum păstrezi câte un contor pentru fiecare cod de culoare. Așa poți afla ce culoare apare cel mai des fără să recitești toate observațiile.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### O cutie pentru fiecare cod

- **Frecvența** este numărul aparițiilor unei valori. O **distribuție** arată cum se împart observațiile între categorii.
- Imaginează-ți patru cutii numerotate de la `0` la `3`. O bilă cu eticheta `2` merge în cutia `2`.
- `frecvente = [0, 0, 0, 0]` pornește cu toate cutiile goale. Poziția `2` păstrează numărul bilelor cu codul `2`, nu locul bilelor în lista originală.
- Pentru codul `x = 2`, citești `frecvente[2]` și îi adaugi `1`. Scrii rezultatul înapoi cu `frecvente[x] = frecvente[x] + 1`.

### Verifică întâi codul

- Condiția `0 <= x and x < len(frecvente)` acceptă numai codurile de la `0` la `3`.
- Verifică ambele limite înainte de accesul la listă. `-1` și `4` sunt coduri respinse, nu etichete de cutii.
- Adună frecvențele și numărul codurilor respinse. Trebuie să obții numărul total de observații.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`21_culori.py`](exemple/21_culori.py).

```python
coduri = [2, 0, 2, 3, 4]
frecvente = [0, 0, 0, 0]
respinse = 0
for x in coduri:
    if 0 <= x and x < len(frecvente):
        frecvente[x] = frecvente[x] + 1
    else:
        respinse = respinse + 1
for k in range(0, len(frecvente)):
    print("Cod", k, ":", frecvente[k])
print("Respinse:", respinse)
```

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 21_culori.py` pe macOS/Linux sau `py -3 21_culori.py` pe Windows.

Introduci observațiile în `coduri`, direct în fișier. După primul cod `2`, lista de frecvențe este `[0, 0, 1, 0]`. Codul `4` schimbă doar `respinse`.

Nu tastezi date după pornire. Compară cu:

```text
Cod 0 : 1
Cod 1 : 0
Cod 2 : 2
Cod 3 : 1
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului.

1. Pentru `[1, 3, 1, -1]`, scrie lista de frecvențe după fiecare cod.
   - **Control:** La final ai un singur cod respins.
   - **Indiciu:** Fiecare cod valid schimbă o singură poziție.

2. Extinde categoriile ca să accepți și codul `4`.
   - **Test:** Datele inițiale dau și `Cod 4 : 1`, iar ultima linie este `Respinse: 0`.
   - **Indiciu:** Condiția folosește deja `len(frecvente)`.

3. Afișează codul cel mai frecvent. La egalitate, afișează codul mai mic. Dacă nu ai coduri valide, afișează `Fara coduri valide`.
   - **Teste:** `[2, 2, 1]` → `2`; `[1, 2]` → `1`; `[-1, 9]` → mesajul.
   - **Indiciu:** Parcurge codurile în ordine. Schimbă alegerea numai pentru o frecvență strict mai mare.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți recupera ordinea observațiilor doar din frecvențe? Dă două liste cu ordine diferită și aceleași frecvențe.

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Listele în tutorialul Python](https://docs.python.org/3/tutorial/introduction.html#lists): vezi cum înlocuiești o valoare din listă.
- [Liste cu Real Python](https://realpython.com/python-list/): caută exemple de citire și modificare a elementelor după index.
- Pentru `n` observații și `k` categorii, citirea codurilor are cost `O(n)`.
- Inițializarea și afișarea frecvențelor au cost `O(k)`. Lista de frecvențe ocupă `O(k)` spațiu.
- În lecția 20 găsești o scurtă explicație a notației `O(...)`.
- Poți număra și direct dintr-un flux, fără să păstrezi lista `coduri`.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 20](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md) · [Cuprins](../../README.md) · [Lecția 22 →](../22-clasa-list-si-operatorii-ei/README.md)
