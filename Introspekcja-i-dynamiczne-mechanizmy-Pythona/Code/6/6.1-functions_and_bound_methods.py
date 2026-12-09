from inspect import isbuiltin, isfunction, ismethod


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
assert isfunction(function) and ismethod(method)
assert method.__func__ is function and method.__self__ is channel
assert method() == function(channel) == "gotowy"
assert Channel.kind.__self__ is Channel
assert isfunction(Channel.normalize)
assert type(vars(Channel)["normalize"]) is staticmethod
assert isbuiltin(len) and not ismethod([].append)
print("Funkcja, metoda instancji, metoda klasy:", function.__name__, method(), Channel.kind())
