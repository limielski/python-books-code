command = input("Włącz lub wyłącz lampę: ").strip()

if command == "włącz":
    print("Lampa świeci.")
elif command == "wyłącz":
    print("Lampa zgasła.")
else:
    print("Nieznane polecenie.")
