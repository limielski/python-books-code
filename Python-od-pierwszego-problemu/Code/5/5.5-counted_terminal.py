rules_shown = False
recognized = 0

while True:
    command = input("1 — zasady, 4 — wejdź, 0 — zakończ: ").strip()
    if command != "1" and command != "4" and command != "0":
        print("Nierozpoznany wpis.")
        continue

    recognized += 1
    if command == "1":
        print("Zasady: odłóż duży bagaż przed wejściem.")
        rules_shown = True
    elif command == "4":
        if rules_shown:
            print("Możesz wejść.")
            break
        print("Najpierw wyświetl zasady.")
    else:
        print("Zakończono na życzenie.")
        break

print(f"Rozpoznane polecenia: {recognized}")
