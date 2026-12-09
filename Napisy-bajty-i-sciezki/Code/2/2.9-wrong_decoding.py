data = "ą".encode("utf-8")
correct = data.decode("utf-8")
wrong = data.decode("latin-1")

print(correct == wrong)
print([f"U+{ord(c):04X}" for c in wrong])
print(wrong.encode("latin-1") == data)
