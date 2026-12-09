text = "ą"
data = text.encode("utf-8")
print(data.hex(" "))
print(len(text), len(data))
print(data.decode("utf-8"))
