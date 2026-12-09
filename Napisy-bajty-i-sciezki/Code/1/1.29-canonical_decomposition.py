import unicodedata

a = "\u0105"
b = "a\u0328"

a_nfd = unicodedata.normalize("NFD", a)
b_nfd = unicodedata.normalize("NFD", b)

print([ord(char) for char in a_nfd])
print([ord(char) for char in b_nfd])
print(a_nfd == b_nfd)
