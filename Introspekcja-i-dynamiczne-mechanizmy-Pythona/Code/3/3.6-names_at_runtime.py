def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 3.6")


class Channel:
    def __init__(self):
        self.__code = "A-01"

    def public_label(self):
        return self.__code


channel = Channel()
check(channel.public_label() == "A-01")
check("__code" not in vars(channel))
check("_Channel__code" in vars(channel))
check(getattr(channel, "__code", None) is None)
check(getattr(channel, "_Channel__code") == "A-01")

setattr(channel, "device-note", "przegląd")
check(getattr(channel, "device-note") == "przegląd")
print("Klucze przestrzeni instancji:", sorted(vars(channel)))
