import inspect


class Answer:
    def __get__(self, instance, owner):
        print("Uruchomiono __get__")
        return 42


class Example:
    value = Answer()


obj = Example()
print(obj.value)  # Uruchamia __get__, potem wypisuje 42
raw = inspect.getattr_static(obj, "value")
print(type(raw).__name__)  # Answer
