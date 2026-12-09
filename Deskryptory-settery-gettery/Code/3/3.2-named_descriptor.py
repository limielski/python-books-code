class NonNegative:
    def __init__(self, name):
        # Zapisujemy nazwę z podkreśleniem, np. '_charge'
        self.private_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        # Pobieramy wartość z obiektu 'instance' (czyli z naszego 'panel')
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        # Zapisujemy sprawdzoną wartość w obiekcie 'instance'
        setattr(instance, self.private_name, value)
