class Panel:
    def __init__(self, charge):
        self.set_charge(charge)

    def get_charge(self):
        return self._charge

    def set_charge(self, new_charge):
        if new_charge < 0:
            raise ValueError(
                "Charge cannot be negative!"
            )

        self._charge = new_charge


# Użycie:
panel = Panel(100)

panel.set_charge(80)
print(panel.get_charge())  # 80

# panel.set_charge(-500)  # ValueError!
