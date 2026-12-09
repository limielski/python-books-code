print("Załadowano moduł raportu")


def render(group):
    return " | ".join(group.reports())
