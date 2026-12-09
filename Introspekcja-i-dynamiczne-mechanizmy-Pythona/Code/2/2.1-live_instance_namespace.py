class Configuration:
    def __init__(self, limit):
        self.limit = limit


device = Configuration(4)
fields = vars(device)
assert fields is device.__dict__

fields["limit"] = 5
assert device.limit == 5

snapshot = dict(fields)
snapshot["limit"] = 9
assert device.limit == 5 and snapshot["limit"] == 9
print("Próg urządzenia:", device.limit)
print("Próg w kopii:", snapshot["limit"])
