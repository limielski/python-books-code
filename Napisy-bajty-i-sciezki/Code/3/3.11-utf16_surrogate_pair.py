n = 0x1F600 - 0x10000
high, low = divmod(n, 1024)
first = 0xD800 + high
second = 0xDC00 + low
print(f"{first:04X} {second:04X}")
decoded = (first - 0xD800) * 1024 + (second - 0xDC00)
assert 0x10000 + decoded == 0x1F600
