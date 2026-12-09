def make_action_counter():
    """Utwórz niezależny licznik wywołań dla jednego stanowiska."""
    count = 0

    def record(action):
        nonlocal count
        count += 1
        return f"{action}: {count}"

    return record


def demonstrate_counters():
    counter_a = make_action_counter()
    counter_b = make_action_counter()

    print(counter_a("A — pomiar"))
    print(counter_a("A — pomiar"))
    print(counter_b("B — pomiar"))
    print(counter_a("A — raport"))
    print(counter_b("B — pomiar"))


demonstrate_counters()
