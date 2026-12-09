class Panel:
    starting_charge = 100

    @classmethod
    def set_starting_charge(cls, value):
        if value <= 0:
            raise ValueError("Poziom naładowania musi być dodatni")
        cls.starting_charge = value


class RemotePanel(Panel):
    pass


RemotePanel.set_starting_charge(150)
print(Panel.starting_charge)   # 100
print(RemotePanel.starting_charge)  # 150
