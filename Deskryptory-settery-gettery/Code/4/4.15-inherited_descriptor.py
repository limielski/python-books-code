class Panel:
    charge = NonNegative()

    def __init__(self, charge):
        self.charge = charge


class RemotePanel(Panel):
    pass


remote = RemotePanel(100)
print(remote.charge)     # 100
# remote.charge = -20   # ValueError
print(Panel.__dict__["charge"] is RemotePanel.charge)  # True
