rules_shown = False
finished = False

while not finished:
    command = input("1 — zasady, 4 — wejdź, 0 — zakończ: ").strip()
    if command == "1":
        print("Zasady: odłóż duży bagaż przed wejściem.")
        rules_shown = True
    elif command == "4":
        if rules_shown:
            print("Możesz wejść.")
            finished = True
        else:
            print("Najpierw wyświetl zasady.")
    elif command == "0":
        print("Zakończono na życzenie.")
        finished = True
    else:
        print("Nieznane polecenie.")

print("Koniec sesji.")
