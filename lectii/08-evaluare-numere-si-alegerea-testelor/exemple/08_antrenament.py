n = 8
contor = 0
for d in range(1, n + 1):
    if n % d == 0 and d % 2 == 0:
        contor = contor + 1
print("Divizori pari:", contor)
