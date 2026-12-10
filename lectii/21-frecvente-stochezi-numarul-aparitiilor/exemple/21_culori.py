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
