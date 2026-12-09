try:
    "Ł".encode("ascii")
except UnicodeEncodeError:
    print("Znak niedostępny w ASCII")
