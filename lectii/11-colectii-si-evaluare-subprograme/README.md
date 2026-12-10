# Lecția 11 — Colecții și evaluare: subprograme

**Săptămâna din planificare:** S12

[← Lecția 10](../10-functii-de-biblioteca-masuratori-si-conversii/README.md) · [Cuprins](../../README.md) · [Lecția 12 →](../12-obiecte-construiesti-o-data-calendaristica/README.md)

## Ținta orei

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20%C8%9Ainta%20orei&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20%C8%9Ainta%20orei%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23%25C8%259Binta-orei%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Folosești funcții predefinite pentru statistici simple, apoi lucrezi independent. Reia cap. 9–10; alocă ultimelor trei sarcini aproximativ 25 de minute.

**În planificare:** Subprograme. **Competențele unității:** 1.5, 2.5, 3.5, 4.5, 5.5, 6.5.

## Concepte și pași

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Concepte%20%C8%99i%20pa%C8%99i&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Concepte%20%C8%99i%20pa%C8%99i%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23concepte-%25C8%2599i-pa%25C8%2599i%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

- Poți pune mai multe valori în ordine scriindu-le între paranteze pătrate, separate prin virgule: [12, 14, 14] este o listă.
    - Azi o folosești ca argument; o studiezi pe larg în cap. 19–25. [] este lista goală. len(valori) numără pozițiile, inclusiv repetițiile; sum(valori) adună; min și max aleg cea mai mică și cea mai mare valoare.
    - Pentru lista goală, len și sum dau 0, dar min și max nu au ce alege (ValueError).
    - Tot pentru lista goală, media prin împărțire ar avea împărțitorul 0.

- Alege un contract al funcției: ce valori primește, ce rezultat întoarce pentru date normale și ce face la zero valori.
    - Funcția de antrenament întoarce un text atât la date normale, cât și la cele goale.
    - Poți separa afișarea de calcul chiar dacă rezultatul calculat este un text.
    - Când scrii exercițiile, alege și testează cazurile-limită înainte de a declara programul gata.

## Exemplu ghidat

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exemplu%20ghidat&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exemplu%20ghidat%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exemplu-ghidat%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Antrenament distinct: un sumar al unor timpi de reacție imaginari. Pentru lista de trei valori, întâi se confirmă că lista nu e goală, apoi se formează textul. La lista goală, return din if încheie imediat apelul. Acest exemplu nu calculează media sau abaterea cerute în evaluare.

Salvează codul ca [`11_sumar.py`](exemple/11_sumar.py) (vezi cap. 1).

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

macOS/Linux: `python3 11_sumar.py`. Windows: `py -3 11_sumar.py` (sau `python 11_sumar.py` dacă așa ai pornit Python în cap. 1).

**Probă 1**

Nu tastezi date în terminal după pornire.

Rezultat în terminal:

```text
Total: 40, n: 3
Extreme: 12 14
Fara masuratori
```

## Exerciții

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Exerci%C8%9Bii&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Exerci%C8%9Bii%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23exerci%25C8%259Bii%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

1. Urmărește pe hârtie o funcție care întoarce max(valori) - min(valori): ce fac cele două apeluri pentru [5, 2, 5]? Controlează separat cazul [7], cu rezultat 0. Indiciu: repetițiile contează la len, nu schimbă extremele.
2. Depanează logica unei medii scrise ca sum(valori) / len(valori) fără validare. Pune verificarea în funcție, astfel încât pentru [] să întoarcă textul „Fara masuratori”. Teste: [] → mesaj, [4, 6] → 5.0, [8] → 8.0. Indiciu: ramura pentru cazul gol trebuie să oprească apelul înainte de împărțire.
3. Construiește abatere_cea_mai_mare(valori, tinta): pentru listă nevidă întoarce distanța maximă față de țintă, rotunjită la o zecimală. Pentru listă goală întoarce „Fara masuratori”. Teste: [18.5, 20, 21], țintă 20 → 1.5; [23, 24], țintă 20 → 4; [] → mesaj. Indiciu: compară distanțele celor două extreme față de țintă; include un test în care cea mai îndepărtată valoare e sub țintă.

## Verificare proprie

[💬 Lasă feedback](https://github.com/nutrina/curs-python/issues/new?title=Lec%C8%9Bia%2011%3A%20Verificare%20proprie&body=%2A%2ALec%C8%9Bia%3A%2A%2A%2011%20%E2%80%94%20Colec%C8%9Bii%20%C8%99i%20evaluare%3A%20subprograme%0A%2A%2ASec%C8%9Biunea%3A%2A%2A%20Verificare%20proprie%0A%2A%2ASursa%3A%2A%2A%20https%3A%2F%2Fgithub.com%2Fnutrina%2Fcurs-python%2Fblob%2Fmain%2Flectii%2F11-colectii-si-evaluare-subprograme%2FREADME.md%23verificare-proprie%0A%0A%2A%2AObserva%C8%9Bie%3A%2A%2A%0A%0A%2A%2ADac%C4%83%20un%20exemplu%20nu%20func%C8%9Bioneaz%C4%83%2C%20ce%20ai%20%C3%AEncercat%20%C8%99i%20ce%20rezultat%20ai%20ob%C8%9Binut%3F%2A%2A%0A%0A%3C%21--%20Nu%20include%20date%20personale.%20--%3E)

Pentru funcțiile scrise, poți indica antetul, argumentele și rezultatul? Notează ce teste ai observat și de ce min nu e apelat pentru [].

---

[← Lecția 10](../10-functii-de-biblioteca-masuratori-si-conversii/README.md) · [Cuprins](../../README.md) · [Lecția 12 →](../12-obiecte-construiesti-o-data-calendaristica/README.md)
