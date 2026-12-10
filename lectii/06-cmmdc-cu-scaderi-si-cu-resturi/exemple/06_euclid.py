a = 20
b = 12
if a > 0 and b > 0:
    x = a
    y = b
    pasi = 0
    while x != y:
        if x > y:
            x = x - y
        else:
            y = y - x
        pasi = pasi + 1
    print("Scaderi:", x, "pasi:", pasi)
    x = a
    y = b
    pasi = 0
    while y != 0:
        rest = x % y
        x = y
        y = rest
        pasi = pasi + 1
    print("Resturi:", x, "pasi:", pasi)
else:
    print("Alege numere pozitive")
