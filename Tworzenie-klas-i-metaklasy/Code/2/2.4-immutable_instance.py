class OrderNumber(int):
    def __new__(cls, value):
        if type(value) is not int or value < 1:
            raise ValueError("Oczekiwano dodatniego numeru")
        return super().__new__(cls, value)


number = OrderNumber(12)
assert type(number) is OrderNumber and number == 12
successor = number + 1
assert type(successor) is int
try:
    OrderNumber(True)
except ValueError:
    print("Odmowa przed utworzeniem numeru")
else:
    raise AssertionError("Oczekiwano odmowy")
print("Wartość niemutowalnego obiektu:", number)
