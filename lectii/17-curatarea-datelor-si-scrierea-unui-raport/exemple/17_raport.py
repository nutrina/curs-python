total = 0
respinse = 0
with open("probe17.txt", "r", encoding="utf-8") as sursa:
    for linie in sursa:
        text = linie.strip()
        if len(text) <= 3 and text.isascii() and text.isdecimal():
            total = total + int(text)
        else:
            respinse = respinse + 1
with open("raport17.txt", "w", encoding="utf-8") as raport:
    raport.write("Total: " + str(total) + "\n")
    raport.write("Respinse: " + str(respinse) + "\n")
print("Raport salvat")
