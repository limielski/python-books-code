text = "Aą"
data = text.encode("utf-8")
print(text[1], type(text[1]).__name__)
print(data[1], type(data[1]).__name__)
print(data[1:2].hex(), type(data[1:2]).__name__)
print(data[-1])
