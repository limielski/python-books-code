class ReadOnlyNumber:
    def __init__(self, number):
        self.number = number

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.number

    def __set__(self, instance, value):
        raise AttributeError("This number is read-only!")


class Room:
    number = ReadOnlyNumber(101)


room = Room()
print(room.number)       # 101
# room.number = 202     # AttributeError!
room.__dict__["number"] = 999
print(room.number)       # Nadal 101


class StoreNumber:
    def __set__(self, instance, value):
        vars(instance)["x"] = value


class Panel:
    x = StoreNumber()


panel = Panel()
panel.x = 17
print(vars(panel))  # {'x': 17}
print(panel.x)      # 17
