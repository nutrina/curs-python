text = input()
if len(text) <= 3 and text.isascii() and text.isdecimal():
    n = int(text)
    if n > 0:
        for d in range(1, n + 1):
            if n % d == 0:
                print("Divizor:", d)
        rest = n
        d = 2
        while d * d <= rest:
            while rest % d == 0:
                print("Factor:", d)
                rest = rest // d
            d = d + 1
        if rest > 1:
            print("Factor:", rest)
    else:
        print("Intrare nevalida")
else:
    print("Intrare nevalida")
