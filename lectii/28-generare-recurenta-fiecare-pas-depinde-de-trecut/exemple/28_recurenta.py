n = 7
termeni = []
a = 0
b = 1
while len(termeni) < n:
    termeni.append(a)
    urmator = a + b
    a = b
    b = urmator
print("Termeni:", termeni)
