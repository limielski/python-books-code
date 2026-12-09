class Gate:
    def __len__(self):
        return 10

    def __bool__(self):
        return False

gate = Gate()
print(len(gate))   # 10
print(bool(gate))  # False
