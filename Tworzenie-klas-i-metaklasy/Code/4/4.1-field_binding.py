class Code:
    def __set_name__(self, owner, name):
        binding = owner, name
        if hasattr(self, "binding") and self.binding != binding:
            raise TypeError("Deskryptor ma już właściciela i nazwę")
        self.binding = binding
        self.storage = "_" + name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        try:
            return vars(instance)[self.storage]
        except KeyError:
            raise AttributeError(self.binding[1]) from None

    def __set__(self, instance, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Kod musi zawierać tekst")
        vars(instance)[self.storage] = value


class Device:
    code = Code()
    site = Code()


class Derived(Device):
    pass


if __name__ == "__main__":
    a, b = Device(), Derived()
    field = Device.code
    inherited = Derived.code
    has_code = hasattr(a, "code")
    assert field.binding == (Device, "code")
    assert inherited is field and not has_code
    a.code, a.site, b.code = "A", "Północ", "B"
    try:
        a.code = " "
    except ValueError:
        if a.code != "A":
            raise AssertionError("Odmowa zmieniła kod")
    else:
        raise AssertionError("Pusty kod powinien być odrzucony")
    values = a.code, a.site, b.code
    assert values == ("A", "Północ", "B")
    assert vars(a) == {"_code": "A", "_site": "Północ"}
    try:
        Device.code.__set_name__(Device, "other")
    except TypeError:
        if field.binding != (Device, "code"):
            raise AssertionError("Zmieniło się powiązanie pola")
    else:
        raise AssertionError("Alias zmieniłby adres istniejących danych")
    print(*values)
