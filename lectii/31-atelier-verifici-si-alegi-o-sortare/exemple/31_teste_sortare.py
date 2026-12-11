def selectie(date):
    a = date.copy()
    for i in range(0, len(a) - 1):
        ales = i
        for j in range(i + 1, len(a)):
            if a[j] < a[ales]:
                ales = j
        temp = a[i]
        a[i] = a[ales]
        a[ales] = temp
    return a

teste = [[], [3], [3, 2, 1], [4, -2, 4]]
corecte = 0
for date in teste:
    rezultat = selectie(date)
    bun = rezultat == sorted(date)
    print(date, "->", rezultat, bun)
    if bun:
        corecte = corecte + 1
print("Trecute:", corecte)

def prin_numarare(date):
    frecvente = [0] * 6
    for cod in date:
        frecvente[cod] = frecvente[cod] + 1
    rezultat = []
    for cod in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[cod]):
            rezultat.append(cod)
    return rezultat

date = [5, 0, 5]
referinta = sorted(date)
print("Ambele, pe", date)
print("Selectie:", selectie(date) == referinta)
print("Numarare:", prin_numarare(date) == referinta)
