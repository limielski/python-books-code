text = "ą"
print(f"U+{ord(text):04X}")
for name in ("utf-8", "utf-16-be", "utf-32-be"):
    print(name, text.encode(name).hex(" "))
