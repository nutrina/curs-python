# Lecția 32 — Evaluare: sortare și justificarea alegerii

**Săptămâna din planificare:** S34

[← Lecția 31](../31-atelier-verifici-si-alegi-o-sortare/README.md) · [Cuprins](../../README.md) · [Lecția 33 →](../33-consolidare-proiect-individual-de-masuratori/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

În lecția 31 ai verificat sortări pe liste diferite.
Acum vei urmări un algoritm, vei repara altul și vei alege o metodă pentru coduri de laborator.
În fiecare caz, testele te ajută să vezi dacă ai rezolvat problema, nu doar dacă programul pornește.

**În planificare:** Metode de sortare a elementelor unei liste. **Competențele unității:** 1.2, 2.2, 3.2, 4.2, 5.2, 6.2.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

### Reia pașii de la lecțiile 29–31

- La selecție, separă zona fixată de zona în care cauți minimul.
- La sortarea prin numărare, stabilește ce poziție îi revine fiecărui cod.
- Când depanezi, verifică întâi dacă ai păstrat numărul de apariții al fiecărei valori.
- Verifică apoi ordinea vecinilor. Valoarea din dreapta trebuie să fie cel puțin egală cu cea din stânga.

### Justifică alegerea

- Spune câte valori sunt posibile și dacă ai nevoie de câte un contor pentru fiecare.
- Separă memoria pentru contoare de aceea pentru o listă rezultat.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament separat: `in_ordine(a)` verifică numai vecinii. Nu sortează și nu numără aparițiile.
Funcția întoarce `False` la prima pereche în ordine greșită. Pentru `[]` nu există o asemenea pereche.

Salvează codul în fișierul text [`32_ordine.py`](exemple/32_ordine.py).
Deschide terminalul în folderul programului (vezi [Pregătirea mediului](../../ghid/pregatire-mediu/README.md)).

```python
def in_ordine(a):
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            return False
    return True

print(in_ordine([0, 2, 2, 5]))
print(in_ordine([2, 1, 4]))
print(in_ordine([]))
```

<!-- sandbox -->

macOS/Linux: `python3 32_ordine.py`. Windows: `py -3 32_ordine.py`.
Dacă în ghid ai folosit `python`, rulează `python 32_ordine.py`.

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
True
False
True
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Păstrează exemplul. Pentru modificări, lucrează într-o copie salvată în același folder.

1. Urmărește selecția minimului. Notează lista și poziția fixată după fiecare pas.
   - **Teste:** `[6, 2, 5, 0]`.
   - **Control:** După primul schimb, indexul `0` conține `0`.
   - **Indiciu:** Caută în toată zona rămasă înainte de schimb.

2. Într-o copie a lecției 30, înlocuiește bucla cu `repetitie` cu `if frecvente[x] > 0:`. Păstrează corpul și repară eroarea observată.
   - **Teste:** `[2, 0, 2]` → `[0, 2, 2]`; `[]` → `[]`.
   - **Control:** Modifică numai refacerea listei.
   - **Indiciu:** Un scor poate apărea de mai multe ori.

3. Alege și adaptează o sortare pentru coduri întregi de laborator de la `0` la `3`.
   - **Teste:** `[3, 0, 1, 0]` → `[0, 0, 1, 3]`; `[]` → `[]`; `[0, 4]` → mesaj.
   - **Control:** La un cod respins, afișează mesajul fără o listă parțială.
   - **Indiciu:** Pornește de la lecția 29 sau 30. Notează de ce ai ales metoda.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Salvează tabelul pașilor, copia reparată și rezultatele testelor tale.
- Compară ce ai obținut cu ce așteptai. Poți explica de ce ai ales metoda pentru codurile de laborator?

## Pentru curioși (opțional)

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2032%3A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2032%20%E2%80%94%20Evaluare%3A%20sortare%20%C8%99i%20justificarea%20alegerii%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Pentru%20curio%C8%99i%20%28op%C8%9Bional%29%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F32-evaluare-sortare-si-justificarea-alegerii%2FREADME.md%23pentru-curio%25C8%2599i-op%25C8%259Bional%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Aceste resurse sunt în afara orei și nu se evaluează.

- [Sortarea din Python (documentația Python, în engleză)](https://docs.python.org/3/howto/sorting.html) — obține un rezultat de referință cu `sorted()`.
- [Sortarea unei liste (Real Python, în engleză)](https://realpython.com/python-sort/) — află când să alegi `.sort()` și când să alegi `sorted()`.
- Adaptează exercițiul 3 pentru `10`–`13`. Dacă alegi numărarea, vezi deplasarea din finalul lecției 30.
- **Teste:** `[13, 10, 11, 10]` → `[10, 10, 11, 13]`; `[10, 14]` → mesaj fără listă; `[]` → `[]`.

[Mai multe resurse și glosar român–englez](../../ghid/resurse/README.md).

---

[← Lecția 31](../31-atelier-verifici-si-alegi-o-sortare/README.md) · [Cuprins](../../README.md) · [Lecția 33 →](../33-consolidare-proiect-individual-de-masuratori/README.md)
