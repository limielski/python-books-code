rules_shown = False
raw = input("1 — pokaż zasady, 4 — wejdź: ")
command = raw.strip()

match command:
    case "1":
        print("Zasady: odłóż duży bagaż przed wejściem.")
        rules_shown = True
    case "4":
        if rules_shown:
            print("Możesz wejść.")
        else:
            print("Najpierw wyświetl zasady.")
    case "":
        print("Nie wpisano polecenia.")
    case _:
        print("Nieznane polecenie.")

print(f"Zasady wyświetlono: {rules_shown}")
