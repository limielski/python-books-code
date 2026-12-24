class ValidatedModel:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        annotations = getattr(cls, "__annotations__", {})

        for field_name, field_type in annotations.items():
            # 1. Tworzymy deskryptor dla danego typu
            descriptor = TypedField(field_type)
            # 2. Podpinamy go pod klasę potomną (np. Panel.charge)
            setattr(cls, field_name, descriptor)
            # 3. Informujemy deskryptor o nazwie pola (ponieważ klasa już powstała)
            descriptor.__set_name__(cls, field_name)

    def __init__(self, **kwargs):
        annotations = getattr(self.__class__, "__annotations__", {})
        for field_name in annotations:
            if field_name not in kwargs:
                raise ValueError(f"Missing required field: '{field_name}'!")
            # Zwykłe setattr uruchamia nasz deskryptor i sprawdza typ!
            setattr(self, field_name, kwargs[field_name])


# Zobacz, jak czysto i zwięźle wygląda teraz definicja klasy Panel:
class Panel(ValidatedModel):
    name: str
    charge: int
    level: int


# Użycie:
panel = Panel(name="Panel A", charge=100, level=15)
print(panel.name, panel.charge)  # Panel A 100

panel.charge = 80               # Działa!
# panel.charge = "dużo"         # Rzuci TypeError: Field 'charge' expects int, got str!
# Panel(name="Panel B", charge=50, level="pięć")  # Rzuci TypeError już w __init__!
