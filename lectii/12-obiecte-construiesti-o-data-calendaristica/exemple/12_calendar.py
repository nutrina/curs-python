import datetime

prima = datetime.date(2027, 3, 1)
a_doua = datetime.date(2027, 3, 15)
print("Luna:", prima.month)
print("Zile in luna:", prima.day, a_doua.day)
print("Prima:", prima.isoformat())
print("A doua:", a_doua.isoformat())
print("Aceeasi luna:", prima.month == a_doua.month)
print("Ziua saptamanii:", prima.weekday())
