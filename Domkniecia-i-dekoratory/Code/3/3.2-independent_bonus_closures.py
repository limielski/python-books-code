def make_bonus(bonus):
    """Zwróć funkcję zachowującą dostęp do wybranej poprawki."""
    def add_bonus(base):
        return base + bonus

    return add_bonus


def demonstrate_bonus():
    plus_three = make_bonus(3)
    plus_seven = make_bonus(7)

    print("Surowy pomiar:", 10)
    print("Poprawka +3:", plus_three(10))
    print("Poprawka +7:", plus_seven(10))
    print("Ponownie +3:", plus_three(5))
    print("Dwie funkcje:", plus_three is not plus_seven)


demonstrate_bonus()
