text = "A\u0105\u20ac\U0001f600"
print(len(text))
for name in ("utf-8", "utf-16-le", "utf-32-le"):
    print(name, len(text.encode(name)))
