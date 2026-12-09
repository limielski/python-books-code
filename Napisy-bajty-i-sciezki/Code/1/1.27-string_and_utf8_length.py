text = "ą"
data = text.encode("utf-8")

print(len(text))
print(len(data))
print(data.hex(" "))
