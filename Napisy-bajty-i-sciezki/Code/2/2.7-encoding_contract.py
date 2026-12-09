text = "Łódź"
data = text.encode("utf-8", errors="strict")
restored = data.decode("utf-8", errors="strict")

print(type(text).__name__)
print(type(data).__name__)
print(type(restored).__name__)
print(restored == text)
