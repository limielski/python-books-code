class Model:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        print(f"Narodziła się nowa klasa: {cls.__name__}")
        # Słownik __annotations__ przechowuje wszystkie pola z dwukropkiem!
        annotations = getattr(cls, "__annotations__", {})
        print(f"Jej zadeklarowane pola i typy to: {annotations}")


class Panel(Model):
    name: str
    charge: int
    speed: float

# UWAGA: Nie tworzymy jeszcze żadnego obiektu Panel!
# Już samo uruchomienie pliku wypisze:
# Narodziła się nowa klasa: Panel
# Jej zadeklarowane pola i typy to: {'name': <class 'str'>, 'charge': <class 'int'>, 'speed': <class 'float'>}
