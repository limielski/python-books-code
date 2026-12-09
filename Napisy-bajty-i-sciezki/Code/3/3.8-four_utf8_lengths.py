for n in (0x41, 0x105, 0x20AC, 0x1F600):
    data = chr(n).encode("utf-8")
    print(f"U+{n:04X}", len(data), data.hex(" "))
