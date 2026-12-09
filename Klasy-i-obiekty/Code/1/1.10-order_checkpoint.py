def pending_order():
    return {"checked": False, "reservoir": None, "approved": False}


def handle(order, command):
    if command == "sprawdź specyfikację":
        order["checked"] = True
        return "sprawdzono"
    if command == "wybierz zasobnik":
        if not order["checked"]:
            return "najpierw specyfikacja"
        order["reservoir"] = "A1"
        return "wybrano"
    if command == "raport":
        return order.copy()
    if command == "zatwierdź":
        if order["reservoir"] is None:
            return "najpierw wybór"
        if order["approved"]:
            return "już zatwierdzono"
        order["approved"] = True
        return "zatwierdzono"
    raise ValueError("Nieznane polecenie")


def run(commands):
    order = pending_order()
    for command in commands:
        before = order.copy()
        outcome = handle(order, command)
        print(command, outcome, "zmiana:", order != before)
    return order


denied = run(("zatwierdź", "wybierz zasobnik", "raport"))
assert denied == pending_order()
accepted = run(("sprawdź specyfikację", "wybierz zasobnik", "raport",
                "zatwierdź", "zatwierdź"))
assert accepted == {"checked": True, "reservoir": "A1", "approved": True}
