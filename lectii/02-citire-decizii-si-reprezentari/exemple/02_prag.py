text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    seminte = int(text)
    if seminte >= 5:
        print("Destule")
    else:
        print("Mai trebuie")
else:
    print("Intrare nevalida")
