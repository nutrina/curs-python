frunze = [2, 4, 4, 1, 5]
zi = 3
print("In ziua 3:", frunze[zi - 1])
for i in range(0, len(frunze)):
    if frunze[i] >= 4:
        print("Zi cu cel putin 4:", i + 1)
