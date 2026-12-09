command = input("Włącz lub wyłącz lampę: ").strip()

match command:
    case "włącz":
        print("Lampa świeci.")
    case "wyłącz":
        print("Lampa zgasła.")
    case _:
        print("Nieznane polecenie.")
