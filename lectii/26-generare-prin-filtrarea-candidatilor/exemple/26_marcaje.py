limita = 20
marcaje = []
for x in range(1, limita + 1):
    if x % 4 == 0 and x % 3 != 0:
        marcaje.append(x)
print("Marcaje:", marcaje)
