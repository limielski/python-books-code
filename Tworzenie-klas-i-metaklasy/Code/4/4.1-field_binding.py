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
    assert Device.code.binding == (Device, "code")
    assert Derived.code is Device.code
    assert not hasattr(a, "code")
    a.code, a.site, b.code = "A", "Północ", "B"
    try:
        a.code = " "
    except ValueError:
        assert a.code == "A"
    else:
        raise AssertionError("Pusty kod powinien być odrzucony")
    assert (a.code, a.site, b.code) == ("A", "Północ", "B")
    assert vars(a) == {"_code": "A", "_site": "Północ"}
    try:
        Device.code.__set_name__(Device, "other")
    except TypeError:
        assert Device.code.binding == (Device, "code")
    else:
        raise AssertionError("Alias zmieniłby adres istniejących danych")
    print(a.code, a.site, b.code)
