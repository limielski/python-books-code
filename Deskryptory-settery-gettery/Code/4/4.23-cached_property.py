class CachedProperty:
    def __init__(self, func):
        self.func = func

    def __set_name__(self, owner, name):
        # Zapisujemy dokładną nazwę pola (bez podkreślenia!),
        # aby przykryć deskryptor wpisem w słowniku obiektu
        self.attr_name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        value = self.func(instance)
        instance.__dict__[self.attr_name] = value
        return value


class Report:
    def __init__(self, data):
        self.data = data

    @CachedProperty
    def summary(self):
        print("Generuję raport...")
        return sum(self.data)


# Testowanie:
r = Report([10, 20, 30])
print(r.summary)  # Generuję raport... -> 60
print(r.summary)  # 60 (pobrane bezpośrednio z r.__dict__["summary"])
