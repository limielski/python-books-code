from datetime import date, datetime

moment = datetime.now()
print(moment)
print(moment.date(), moment.time())
print("Osobne pytanie o dzień:", date.today())
