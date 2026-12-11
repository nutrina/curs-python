# Lecția 29 — Sortare prin selecția minimului

**Săptămâna din planificare:** S31

[← Lecția 28](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md) · [Cuprins](../../README.md) · [Lecția 30 →](../30-sortare-cu-lista-de-frecvente/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 28 ai repetat același pas pentru a genera numere.
Acum vei repeta un pas ca să pui numerele de la mic la mare.
Metoda te ajută să ordonezi un set scurt de măsurători fără să pierzi valorile egale.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Alege cea mai mică dintre cărțile rămase

Pune patru cărți de joc pe masă: `[5, 1, 4, 1]`.
Găsește cea mai mică din rând. Schimb-o cu prima carte.

Repetă, dar caută numai în dreapta cărților deja fixate. Aceasta este **sortarea prin selecția minimului**.
După fiecare pas, partea fixată conține cele mai mici valori, în ordine. O regulă care rămâne adevărată după fiecare pas se numește **invariant**.

### Două bucle, două sarcini

- Bucla cu `i` alege locul de completat. La început, candidatul la minim este chiar la `poz_min = i`.
- Bucla cu `j` verifică restul. `range(i + 1, len(a))` începe imediat după `i` și ajunge la ultima poziție.
- Pentru `i = 1` într-o listă cu patru valori, `j` verifică pozițiile `2` și `3`.
- Dacă `a[j] < a[poz_min]`, actualizezi numai `poz_min`. Încă nu schimbi cărțile.

### Schimbă după ce ai terminat căutarea

La fel ca în lecția 28, salvezi o valoare înainte să o suprascrii. `temporar` este mâna liberă în care ții prima carte în timpul schimbului.

- Încearcă pe hârtie: în `[5, 1, 4, 1]`, primul schimb pune `1` în față.
- Când mai rămâne o singură carte, ea e deja la locul ei. Lista goală nu cere niciun pas.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

La primul pas, minimul este la indexul `1`. Apoi cauți doar în dreapta primei poziții.
La al doilea pas, celălalt `1` trece pe poziția `1`. La al treilea, `4` este deja la locul lui.

Salvează codul în fișierul text [`29_selectie.py`](exemple/29_selectie.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
valori = [5, 1, 4, 1]
a = valori.copy()
for i in range(0, len(a) - 1):
    poz_min = i
    for j in range(i + 1, len(a)):
        if a[j] < a[poz_min]:
            poz_min = j
    temporar = a[i]
    a[i] = a[poz_min]
    a[poz_min] = temporar
    print("Pas", i + 1, ":", a)
print("Sortata:", a)
```

<!-- sandbox -->

macOS/Linux: `python3 29_selectie.py`. Windows: `py -3 29_selectie.py`.
Dacă în ghid ai folosit `python`, rulează `python 29_selectie.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Pas 1 : [1, 5, 4, 1]
Pas 2 : [1, 1, 4, 5]
Pas 3 : [1, 1, 4, 5]
Sortata: [1, 1, 4, 5]
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Notează `i` și `poz_min` la sfârșitul fiecărei căutări.
   - **Teste:** Pornește de la `[7, 3, 2]`.
   - **Control:** Primul minim este la indexul `2`.
   - **Indiciu:** Un candidat la minim poate fi înlocuit de mai multe ori.

2. Într-o copie, evită schimbul când `poz_min` este chiar `i`.
   - **Teste:** `[5, 1, 4, 1]` → `[1, 1, 4, 5]`; `[1, 2, 3]` → neschimbat.
   - **Control:** Afișează pasul chiar și când nu schimbi nimic.
   - **Indiciu:** Pune condiția doar în jurul celor trei atribuiri ale schimbului.

3. Sortează descrescător prin selecție. Păstrează lista de la început.
   - **Teste:** `[2, -1, 2]` → `[2, 2, -1]`; `[]` → `[]`.
   - **Control:** Ambele apariții ale lui `2` rămân.
   - **Indiciu:** Schimbă criteriul de alegere, nu direcția parcurgerii.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Poți arăta care este partea fixată după doi pași?
- De ce faci schimbul numai după căutare?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2029%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2029%20%E2%80%94%20Sortare%20prin%20selec%C8%9Bia%20minimului%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F29-sortare-prin-selectia-minimului%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Sortarea din Python (documentația Python, în engleză)](https://docs.python.org/3/howto/sorting.html) — compară metoda scrisă de tine cu `sorted()`.
- [Sortarea unei liste (Real Python, în engleză)](https://realpython.com/python-sort/) — compară `sorted()` cu metoda `.sort()`.
- [Python Tutor (în engleză)](https://pythontutor.com/python-compiler.html#mode=edit) — lipește exemplul și apasă **Visualize Execution**, apoi **Next**. Vezi pas cu pas cum se schimbă fiecare variabilă. Nu lipi date personale: codul ajunge pe serverul lor.
- Numără comparațiile pentru `n` cărți: întâi `n - 1`, apoi `n - 2`, până la `1`. Suma este `n * (n - 1) / 2`, chiar dacă lista era ordonată. Costul este notat `O(n²)`.
- Schimbul cere o singură valoare salvată. Copia care protejează originalul cere însă loc pentru alte `n` valori.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 28](../28-generare-recurenta-fiecare-pas-depinde-de-trecut/README.md) · [Cuprins](../../README.md) · [Lecția 30 →](../30-sortare-cu-lista-de-frecvente/README.md)
