command = "pomoc"

match command:
    case "pokaż" | "pomoc":
        print("Wyświetlam opis.")
    case other if other.startswith("pokaż "):
        print("Polecenie pokaż nie przyjmuje dodatkowych słów.")
    case _:
        print("Nie rozpoznano polecenia.")
