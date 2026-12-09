data = bytes.fromhex("00 ff 80 2a")
try:
    data[3] = 7
except TypeError:
    print("bytes jest niezmienny")
