probe_a = 18
probe_b = 12
if probe_a > 0 and probe_b > 0:
    a = probe_a
    b = probe_b
    while b != 0:
        rest = a % b
        a = b
        b = rest
    kituri = a
    pe_kit_a = probe_a // kituri
    pe_kit_b = probe_b // kituri
    print("Kituri:", kituri)
    print("Pe kit:", pe_kit_a, pe_kit_b)
    print("Control:", kituri * pe_kit_a, kituri * pe_kit_b)
else:
    print("Cantitatile trebuie sa fie pozitive")
