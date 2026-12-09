text = "Łódź"

for encoding in ("utf-8", "utf-16-le", "cp1250"):
    data = text.encode(encoding)
    print(encoding, data.hex(" "), len(data))
