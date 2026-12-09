text = "żółć"
data = text.encode("utf-8")
print(type(text).__name__, len(text))
print(type(data).__name__, len(data))
print(data.hex(" "))
print(data.decode("utf-8") == text)
