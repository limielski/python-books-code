trace = []


class Reading:
    pool = {}

    def __new__(cls, code):
        trace.append(("new", code))
        if code is None:
            return None
        key = (cls, code)
        if key not in cls.pool:
            cls.pool[key] = super().__new__(cls)
        return cls.pool[key]

    def __init__(self, code):
        trace.append(("init", code))
        self.code = code


first = Reading("A")
second = Reading("A")
missing = Reading(None)
assert first is second and missing is None
assert trace == [("new", "A"), ("init", "A"), ("new", "A"), ("init", "A"), ("new", None)]


class BadInit:
    def __init__(self):
        return 1


try:
    BadInit()
except TypeError:
    print("Inicjalizator ma zwracać None")
else:
    raise AssertionError("Oczekiwano TypeError")
initializations = trace.count(("init", "A"))
print("Ta sama instancja, dwa wywołania init:", first is second and initializations == 2)
