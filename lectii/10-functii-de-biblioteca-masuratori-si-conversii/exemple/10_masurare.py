import math

dx = float("-2.5")
dy = 6
lungime = math.sqrt(dx ** 2 + dy ** 2)
eticheta = "Proba " + str(7)
print(eticheta)
print("Abatere:", abs(dx))
print("Spre zero:", int(dx))
print("In jos:", math.floor(dx))
print("Distanta:", round(lungime, 2))
