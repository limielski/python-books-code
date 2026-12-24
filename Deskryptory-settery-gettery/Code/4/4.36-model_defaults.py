class ValidatedModel:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        annotations = getattr(cls, "__annotations__", {})
        cls._defaults = {}

        for field_name, field_type in annotations.items():
            # Jeśli w klasie podano wartość domyślną (np. level: int = 1), zapamiętujemy ją
            if hasattr(cls, field_name):
                cls._defaults[field_name] = getattr(cls, field_name)

            descriptor = TypedField(field_type)
            setattr(cls, field_name, descriptor)
            descriptor.__set_name__(cls, field_name)

    def __init__(self, **kwargs):
        annotations = getattr(self.__class__, "__annotations__", {})
        for field_name in annotations:
            if field_name in kwargs:
                value = kwargs[field_name]
            elif field_name in self._defaults:
                value = self._defaults[field_name]
            else:
                raise ValueError(f"Missing required field: '{field_name}'!")
            # Przepuszczamy wartość przez deskryptor (sprawdzi typ nawet dla domyślnej!)
            setattr(self, field_name, value)


class Panel(ValidatedModel):
    name: str
    charge: int = 100
    level: int = 1


# Testowanie:
panel1 = Panel(name="Panel A")
print(panel1.name, panel1.charge, panel1.level)  # Panel A 100 1
panel2 = Panel(name="Panel B", charge=80)
print(panel2.name, panel2.charge, panel2.level)  # Panel B 80 1
