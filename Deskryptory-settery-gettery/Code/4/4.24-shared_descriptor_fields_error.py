shared = NonNegative()


class Panel:
    charge = shared
    reserve = shared


panel = Panel()
panel.charge = 100
panel.reserve = 20
print(panel.charge)  # 20, a nie 100!
print(panel.reserve)    # 20
