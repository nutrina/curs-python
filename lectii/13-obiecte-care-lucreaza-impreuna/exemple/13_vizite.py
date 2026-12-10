import datetime

start = datetime.date(2027, 1, 26)
pauza = datetime.timedelta(days=7)
urmatoarea = start + pauza
interval = urmatoarea - start
print("Start:", start.isoformat())
print("Urmatoarea:", urmatoarea.isoformat())
print("Pauza:", interval.days)
