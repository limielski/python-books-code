class Panel:
    @staticmethod
    def valid_charge(value):
        return isinstance(value, int) and value >= 0


print(Panel.valid_charge(100))  # True
print(Panel.valid_charge(-5))   # False
print(Panel.valid_charge("100"))  # False
