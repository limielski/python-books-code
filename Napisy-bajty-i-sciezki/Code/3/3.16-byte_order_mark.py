text = "A"
for name in ("utf-8", "utf-8-sig", "utf-16", "utf-32"):
    data = text.encode(name)
    print(name, len(data), data.hex(" "))
    assert data.decode(name) == text
