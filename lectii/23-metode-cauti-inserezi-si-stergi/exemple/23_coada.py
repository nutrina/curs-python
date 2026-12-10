coada = [8, 4, 8]
if 8 in coada:
    print("Primul 8:", coada.index(8))
print("Aparitii 8:", coada.count(8))
coada.insert(1, 6)
coada.append(9)
scos = coada.pop(2)
print("Scos:", scos)
print("Ramas:", coada)
