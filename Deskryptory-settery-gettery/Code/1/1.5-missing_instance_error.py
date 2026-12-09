class Panel:
    def recharge(self, points):
        return points


try:
    Panel.recharge(5)
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
