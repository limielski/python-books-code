import unicodedata

for text in ("\u00e9", "e\u0301"):
    for char in text:
        print(f"U+{ord(char):04X}", unicodedata.name(char))
    print("Długość:", len(text))
