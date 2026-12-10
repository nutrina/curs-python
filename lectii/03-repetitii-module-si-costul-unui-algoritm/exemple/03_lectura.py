text = input()
if len(text) == 1 and text.isascii() and text.isdecimal():
    n = int(text)
    total = 0
    for zi in range(1, n + 1):
        total = total + zi
    print("Pagini:", total)
else:
    print("Intrare nevalida")
