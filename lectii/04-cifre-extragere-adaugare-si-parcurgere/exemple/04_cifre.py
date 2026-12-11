text = input()
if len(text) <= 6 and text.isascii() and text.isdecimal():
    if len(text) > 1 and text.startswith("0"):
        print("Intrare nevalida")
    else:
        n = int(text)
        copie = n
        if copie == 0:
            print("Cifra:", 0)
        while copie > 0:
            print("Cifra:", copie % 10)
            copie = copie // 10
        print("Dreapta:", n * 10 + 8)
else:
    print("Intrare nevalida")
