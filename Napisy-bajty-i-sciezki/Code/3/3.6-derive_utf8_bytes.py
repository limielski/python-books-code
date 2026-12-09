n = ord("ą")
upper, lower = divmod(n, 64)
first = 192 + upper
second = 128 + lower
print(first, second)
data = bytes([first, second])
print(data.hex(" "))
assert data == "ą".encode("utf-8")
