text = "ą"
print(text.encode("utf-32-be").hex(" "))
print(text.encode("utf-32-le").hex(" "))
