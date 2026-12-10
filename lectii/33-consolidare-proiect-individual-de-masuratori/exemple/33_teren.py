def incarca(nume):
    valori = []
    with open(nume, "r", encoding="utf-8") as f:
        for linie in f:
            text = linie.strip()
            if len(text) <= 2 and text.isascii() and text.isdecimal():
                valori.append(int(text))
    return valori

def afiseaza(valori):
    if len(valori) == 0:
        print("Fara date valide")
    else:
        print("Cronologic:", valori)
        print("Ordonat:", sorted(valori))
        print("Media:", round(sum(valori) / len(valori), 1))

date = incarca("teren33.txt")
afiseaza(date)
