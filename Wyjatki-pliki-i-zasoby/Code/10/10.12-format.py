from datetime import datetime

visit = datetime(2028, 1, 2, 9, 5, 7, 42000)
print(visit.strftime("%d.%m.%Y, godz. %H:%M"))
print(f"raport-{visit:%Y%m%d-%H%M%S}.json")
print(visit.strftime("%H:%M:%S.%f"))
print(visit.second, visit.microsecond)
