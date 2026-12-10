def sumar(valori):
    if len(valori) == 0:
        return "Fara masuratori"
    return "Total: " + str(sum(valori)) + ", n: " + str(len(valori))

masuratori = [12, 14, 14]
print(sumar(masuratori))
print("Extreme:", min(masuratori), max(masuratori))
print(sumar([]))
