# Lecția 19 — Liste: ordine, poziții și moduri de acces

**Săptămâna din planificare:** S20

[← Lecția 18](../18-evaluare-obiecte-interfata-si-fisiere/README.md) · [Cuprins](../../README.md) · [Lecția 20 →](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 18 ai citit în ordine rândurile unui fișier. Acum pui măsurătorile într-o listă, ca să poți sări direct la o zi cunoscută. Vei parcurge și lista întreagă când cauți toate zilele care respectă o regulă.

**În planificare:** Modelul conceptual liniar – listă. **Competențele unității:** 1.1, 2.1, 3.1, 4.1, 5.1, 6.1.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Scrie o listă

- O **listă** este o colecție ordonată. Fiecare valoare din ea este un **element**.
- Scrii elementele între paranteze drepte și le separi cu virgule: `lista = [2, 4, 4]`.
- Elementele pot fi egale. `[]` este lista fără elemente.

### Sari la o poziție

- Imaginează-ți un raft cu sertare numerotate de la `0`. **Indexul** este numărul sertarului.
- `lista[0]` citește primul element, `2`. Treci direct la sertar fără să le deschizi pe celelalte: acesta este **accesul direct**.
- `len(lista)` dă numărul elementelor. Dacă lista are elemente, `lista[len(lista) - 1]` îl citește pe ultimul.
- `IndexError` înseamnă că indexul nu există. `[][0]` nu găsește niciun element.

### Treci pe rând prin poziții

- Dacă asculți o casetă audio fără să sari, înregistrezi ce auzi în ordine. Citirea rândurilor din lecția 17 merge așa: este **acces secvențial**.
- `for valoare in lista:` trece prin valori în ordine. Nu îți dă automat indexul.
- Cu `for i in range(0, len(lista)):` obții pe rând indicii. În buclă, `lista[i]` dă valoarea.
- Dacă `i` este indexul, `i + 1` este numărul zilei în jurnal.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Salvează codul ca [`19_frunze.py`](exemple/19_frunze.py).

```python
frunze = [2, 4, 4, 1, 5]
zi = 3
print("In ziua 3:", frunze[zi - 1])
for i in range(0, len(frunze)):
    if frunze[i] >= 4:
        print("Zi cu cel putin 4:", i + 1)
```

<!-- sandbox -->

În terminal, intră în folderul fișierului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).
Rulează `python3 19_frunze.py` pe macOS/Linux sau `py -3 19_frunze.py` pe Windows.

Pentru ziua `3`, citești direct la indexul `2`. Pentru pragul de `4` frunze, verifici fiecare valoare. Cele două valori `4` apar în zile diferite.

Nu tastezi date după pornire. Compară rezultatul:

```text
In ziua 3: 4
Zi cu cel putin 4: 2
Zi cu cel putin 4: 3
Zi cu cel putin 4: 5
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Lucrează în copii ale exemplului.

1. Pentru `[5, 1, 5, 2]`, prezice valoarea la indexul `2` și zilele cu cel puțin `4` frunze.
   - **Control:** Pentru `[4]` există o singură zi eligibilă: ziua `1`.
   - **Indiciu:** Numerotează pozițiile de la `0`, zilele de la `1`.

2. Înlocuiește afișarea zilei `3` cu valoarea din ultima zi. Schimbă și eticheta.
   - **Teste:** `[2, 4, 1]` → valoarea `1`; `[]` → `Fara zile`.
   - **Indiciu:** Verifică întâi `len(frunze)`.

3. Afișează zilele în care valoarea a crescut față de ziua precedentă.
   - **Teste:** `[2, 4, 4, 1, 5]` → zilele `2` și `5`; `[4]` → nicio zi.
   - **Indiciu:** Începe cu a doua zi. Compară cu vecinul din stânga.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Când e suficient să citești o singură poziție? De ce nu ajunge când vrei toate zilele care trec de un prag?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2019%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2019%20%E2%80%94%20Liste%3A%20ordine%2C%20pozi%C8%9Bii%20%C8%99i%20moduri%20de%20acces%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F19-liste-ordine-pozitii-si-moduri-de-acces%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Această secțiune nu intră în timpul orei și nu se evaluează. Resursele externe sunt în engleză.

- [Tutorialul oficial Python](https://docs.python.org/3/tutorial/): caută „Lists” și explorează ce poți scrie între parantezele drepte.
- [Liste cu Real Python](https://realpython.com/python-list/): compară accesul la o poziție cu trecerea prin toată lista.

Pentru alte lecturi și pentru glosarul român–englez, vezi [Resurse suplimentare](../../ghid/resurse/README.md).

---

[← Lecția 18](../18-evaluare-obiecte-interfata-si-fisiere/README.md) · [Cuprins](../../README.md) · [Lecția 20 →](../20-parcurgere-fara-memorarea-tuturor-valorilor/README.md)
