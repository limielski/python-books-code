class Channel:
    def __init__(self):
        self.__code = "A-01"

    def public_label(self):
        return self.__code


channel = Channel()
assert channel.public_label() == "A-01"
assert "__code" not in vars(channel)
assert "_Channel__code" in vars(channel)
assert getattr(channel, "__code", None) is None
assert getattr(channel, "_Channel__code") == "A-01"

setattr(channel, "device-note", "przegląd")
assert getattr(channel, "device-note") == "przegląd"
print("Klucze przestrzeni instancji:", sorted(vars(channel)))
