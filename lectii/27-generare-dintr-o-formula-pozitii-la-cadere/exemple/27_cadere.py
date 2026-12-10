def distanta(t):
    g = 9.8
    return 0.5 * g * t ** 2

observatii = []
for i in range(0, 5):
    timp = i * 0.5
    observatii.append(round(distanta(timp), 1))
print("Metri:", observatii)
