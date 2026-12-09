a = bytes.fromhex("00 ff 80 2a")
b = bytes.fromhex("00 ff 80 07")
print(len(a) == len(b))
print(a == b)
