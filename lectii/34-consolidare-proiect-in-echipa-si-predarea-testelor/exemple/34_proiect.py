def genereaza(n):
    stare = 1
    date = []
    for i in range(0, n):
        date.append(stare)
        stare = (2 * stare + 1) % 5
    return date

def ordoneaza_coduri(date):
    frecvente = [0] * 5
    for cod in date:
        frecvente[cod] = frecvente[cod] + 1
    rezultat = []
    for cod in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[cod]):
            rezultat.append(cod)
    return rezultat

date = genereaza(6)
print("Generate:", date)
print("Ordonate:", ordoneaza_coduri(date))
print("Pentru zero:", ordoneaza_coduri(genereaza(0)))
