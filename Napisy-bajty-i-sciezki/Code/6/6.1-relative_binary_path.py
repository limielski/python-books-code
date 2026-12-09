with open("dane/proba.bin", "rb") as stream:
    data = stream.read()
print(data.hex(" "))
