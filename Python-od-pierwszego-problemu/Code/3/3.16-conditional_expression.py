free_seats = 0

if free_seats > 0:
    message = "Wolne miejsca"
else:
    message = "Brak miejsc"

label = "Wolne miejsca" if free_seats > 0 else "Brak miejsc"
print("Instrukcja:", message)
print("Wyrażenie:", label)

cost = 120
bookings = 0
average = cost / bookings if bookings > 0 else 0
print("Koszt na rezerwację:", average)
