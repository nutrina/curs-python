brut = [18, 31, 20, -1, 18, 0]
curat = []
for x in brut:
    if 0 <= x and x <= 30:
        curat.append(x)
print("Sursa:", brut)
print("Curat:", curat)
print("In ordine:", sorted(curat))
print("Aparitii 18:", curat.count(18))
