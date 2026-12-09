original = bytes.fromhex("00 ff 80 2a")
working = bytearray(original)
working[3] = 7
result = bytes(working)

print(original.hex(" "))
print(result.hex(" "))
