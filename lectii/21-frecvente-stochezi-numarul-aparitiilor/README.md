# Lecția 21 — Frecvențe: stochezi numărul aparițiilor

**Săptămâna din planificare:** S22

[← Lecția 20](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md) · [Cuprins](../../README.md) · [Lecția 22 →](../22-clasa-list-si-operatorii-ei/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Modelezi o distribuție pentru categorii numerotate. Reia accesul la poziții din cap. 19 și ideea de contor din cap. 20.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- O listă de frecvențe ține la poziția k numărul de apariții ale valorii k.
    - O poziție de frecvență nu spune unde s-a aflat valoarea în lista originală.
    - Dacă ai categorii 0, 1, 2, 3, aloci [0, 0, 0, 0].
    - Pentru un x valid, frecvente[x] = frecvente[x] + 1 actualizează o singură poziție.
    - Validarea înainte de indexare este importantă: 4 nu are loc în listă, iar -1 ar însemna în Python ultima poziție, nu o categorie validă.

- Dacă n observații sunt parcurse și ai k categorii, inițializarea și afișarea pot costa O(k), actualizările O(n), iar lista ocupă O(k) spațiu.
    - Poți calcula frecvențe și dintr-un flux, fără să păstrezi lista originală.
    - În exemplu păstrăm lista ca să poți vedea ordinea inițială; construim separat distribuția.
    - Verificarea utilă: suma frecvențelor plus numărul de coduri respinse trebuie să refacă totalul observațiilor.

- Operatorul `<` înseamnă „strict mai mic”.
    - Dacă lista are 4 poziții, ultimul index este 3: condiția `x < len(frecvente)` acceptă 3, dar nu 4.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Datele sunt coduri de culoare 0–3, introduse în cod. Primul 2 schimbă poziția 2 de la 0 la 1; al doilea 2 o schimbă la 2. Codul 4 nu actualizează nicio categorie.

Salvează codul ca [`21_culori.py`](exemple/21_culori.py) (vezi cap. 1).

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

macOS/Linux: `python3 21_culori.py`. Windows: `py -3 21_culori.py` (sau `python 21_culori.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Cod 0 : 1
Cod 1 : 0
Cod 2 : 2
Cod 3 : 1
Respinse: 1
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește lista de frecvențe după fiecare valoare din [1, 3, 1, −1]. Control: la final apare o singură valoare respinsă. Indiciu: fiecare actualizare schimbă doar o poziție.
2. Extinde codurile la 0–4. Test: datele inițiale dau și „Cod 4 : 1”, iar „Respinse: 0”. Indiciu: condiția folosește deja lungimea listei; unde stabilești lungimea?
3. Afișează categoria cea mai frecventă dintre cele existente. La egalitate afișează codul mai mic; la nicio observație validă afișează un mesaj. Teste: [2, 2, 1] → 2; [1, 2] → 1; [−1, 9] → mesaj. Indiciu: după numărare, caută maximul frecvențelor în ordine de cod și păstrează prima poziție la egalitate.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2021%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2021%20%E2%80%94%20Frecven%C8%9Be%3A%20stochezi%20num%C4%83rul%20apari%C8%9Biilor%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F21-frecvente-stochezi-numarul-aparitiilor%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Poți găsi ordinea datelor inițiale din distribuție? Dă două ordini diferite care produc aceleași frecvențe.

---

[← Lecția 20](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md) · [Cuprins](../../README.md) · [Lecția 22 →](../22-clasa-list-si-operatorii-ei/README.md)
