n = int(input())
if n == 0:
    print("Fara date")
else:
    prima = int(input())
    total = prima
    maxim = prima
    for i in range(1, n):
        x = int(input())
        total = total + x
        if x > maxim:
            maxim = x
    print("Total:", total)
    print("Maxim:", maxim)
