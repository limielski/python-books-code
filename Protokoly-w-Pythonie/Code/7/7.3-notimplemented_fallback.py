class Badge:
    def __eq__(self, other):
        if isinstance(other, str):
            return other == "VIP"
        return NotImplemented

badge = Badge()
print(badge == "VIP")  # True
print("VIP" == badge)  # True
