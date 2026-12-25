from inspect import isbuiltin, isfunction, ismethod


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 6.1")


class Channel:
    def open(self):
        return "gotowy"

    @classmethod
    def kind(cls):
        return cls.__name__

    @staticmethod
    def normalize(code):
        return code.upper()


channel = Channel()
function = vars(Channel)["open"]
method = channel.open
check(isfunction(function) and ismethod(method))
check(method.__func__ is function and method.__self__ is channel)
check(method() == function(channel) == "gotowy")
check(Channel.kind.__self__ is Channel)
check(isfunction(Channel.normalize))
check(type(vars(Channel)["normalize"]) is staticmethod)
check(isbuiltin(len) and not ismethod([].append))
print("Funkcja, metoda instancji, metoda klasy:", function.__name__, method(), Channel.kind())
