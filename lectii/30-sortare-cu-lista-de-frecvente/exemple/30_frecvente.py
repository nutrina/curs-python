scoruri = [5, 2, 0, 5, 2]
frecvente = [0] * 6
valide = True
for scor in scoruri:
    if 0 <= scor and scor < len(frecvente):
        frecvente[scor] = frecvente[scor] + 1
    else:
        valide = False
if valide:
    rezultat = []
    for x in range(0, len(frecvente)):
        for repetitie in range(0, frecvente[x]):
            rezultat.append(x)
    print("Sortata:", rezultat)
else:
    print("Scor in afara intervalului")
