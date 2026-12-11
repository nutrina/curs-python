coduri = [8, 4, 8]
if 8 in coduri:
    print("Primul 8:", coduri.index(8))
print("Aparitii 8:", coduri.count(8))
coduri.insert(1, 6)
coduri.append(9)
scos = coduri.pop(2)
print("Scos:", scos)
print("Ramas:", coduri)
