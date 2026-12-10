def in_ordine(a):
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            return False
    return True

print(in_ordine([0, 2, 2, 5]))
print(in_ordine([2, 1, 4]))
print(in_ordine([]))
