text = chr(0x1F600)
print(len(text))
print(text.encode("utf-16-be").hex(" "))
print(text.encode("utf-16-le").hex(" "))
