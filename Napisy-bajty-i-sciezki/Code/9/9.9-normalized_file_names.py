import unicodedata

a = "\u00e9.txt"
b = "e\u0301.txt"
print(a == b)
print(unicodedata.normalize("NFC", a) ==
      unicodedata.normalize("NFC", b))
