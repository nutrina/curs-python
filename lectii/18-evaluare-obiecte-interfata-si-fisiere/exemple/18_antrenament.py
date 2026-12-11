import datetime


def numara_observatii(nume):
    total = 0
    with open(nume, "r", encoding="utf-8") as jurnal:
        for linie in jurnal:
            if linie.strip() != "":
                total = total + 1
    return total


data = datetime.date(2027, 5, 12)
print("Luna jurnalului:", data.month)
print("Observatii:", numara_observatii("jurnal18.txt"))
