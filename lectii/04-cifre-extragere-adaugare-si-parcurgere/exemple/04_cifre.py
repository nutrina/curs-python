text = input()
if len(text) <= 6 and text.isascii() and text.isdecimal():
    if len(text) > 1 and text[0] == "0":
        print("Intrare nevalida")
    else:
        n = int(text)
        copie = n
        k = 0
        if copie == 0:
            print("Cifra:", 0)
            k = 1
        while copie > 0:
            print("Cifra:", copie % 10)
            copie = copie // 10
            k = k + 1
        print("Dreapta:", n * 10 + 8)
        print("Stanga:", 8 * 10 ** k + n)
else:
    print("Intrare nevalida")
