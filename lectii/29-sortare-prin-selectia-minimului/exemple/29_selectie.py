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
