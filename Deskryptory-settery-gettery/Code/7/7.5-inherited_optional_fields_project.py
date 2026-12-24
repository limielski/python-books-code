_MISSING = object()


class Field:
    def __init__(self, expected_type, *, default=_MISSING,
                 optional=False):
        self.expected_type = expected_type
        self.default = default
        self.optional = optional

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.name in instance.__dict__:
            return instance.__dict__[self.name]
        if self.default is not _MISSING:
            return self.default
        raise AttributeError(f"Brak wartości pola {self.name}")

    def __set__(self, instance, value):
        if value is None and self.optional:
            instance.__dict__[self.name] = None
            return
        if not isinstance(value, self.expected_type):
            raise TypeError(
                f"{self.name}: oczekiwano "
                f"{self.expected_type.__name__}"
            )
        instance.__dict__[self.name] = value


class ValidatedModel:
    @classmethod
    def fields(cls):
        result = {}
        for base in reversed(cls.__mro__):
            for name, value in vars(base).items():
                if isinstance(value, Field):
                    result[name] = value
                elif name in result:
                    del result[name]
        return result

    def __init__(self, **values):
        errors = []
        fields = type(self).fields()
        for name, field in fields.items():
            if name in values:
                value = values[name]
            elif field.default is not _MISSING:
                value = field.default
            elif field.optional:
                value = None
            else:
                errors.append(f"{name}: wymagane pole")
                continue
            try:
                setattr(self, name, value)
            except (TypeError, ValueError) as exc:
                errors.append(str(exc))
        for name in values:
            if name not in fields:
                errors.append(f"{name}: nieznane pole")
        if errors:
            raise ValueError("Błędy danych:\n" + "\n".join(errors))


class Device(ValidatedModel):
    name = Field(str)


class Panel(Device):
    charge = Field(int, default=100)
    nickname = Field(str, optional=True)


panel = Panel(name="Ada")
print(panel.name)      # Ada
print(panel.charge)    # 100
print(panel.nickname)  # None

try:
    Panel(name=123, charge="dużo", extra=True)
except ValueError as exc:
    print(exc)
