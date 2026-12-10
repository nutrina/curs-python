masuratori = [7, 2, 7, 4]
ordonate = masuratori.copy()
ordonate.sort()
print("Cronologic:", masuratori)
print("Crescator:", ordonate)
print("Descrescator:", sorted(masuratori, reverse=True))
ordonate.remove(7)
print("Fara primul 7:", ordonate)
