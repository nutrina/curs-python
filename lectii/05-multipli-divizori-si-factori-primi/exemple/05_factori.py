text = input()
if len(text) <= 3 and text.isascii() and text.isdecimal():
    n = int(text)
    if n > 0:
        for candidat in range(1, n + 1):
            if n % candidat == 0:
                print("Divizor:", candidat)
        ramas = n
        d = 2
        while ramas > 1:
            if ramas % d == 0:
                print("Factor:", d)
                ramas = ramas // d
            else:
                d = d + 1
    else:
        print("Intrare nevalida")
else:
    print("Intrare nevalida")
