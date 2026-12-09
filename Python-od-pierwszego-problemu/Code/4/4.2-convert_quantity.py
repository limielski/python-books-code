text = input("Ile porcji dodać? ")

if text == "1" or text == "2" or text == "3":
    portions = int(text)
    print("Razem porcji:", 4 + portions)
else:
    print("Wpisz 1, 2 albo 3.")
