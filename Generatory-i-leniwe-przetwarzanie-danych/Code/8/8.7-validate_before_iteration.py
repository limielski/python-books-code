def squares(count):
    if count < 0:
        raise ValueError("Ujemny limit")
    return (n * n for n in range(count))

try:
    stream = squares(-1)
except ValueError:
    print("Niepoprawny argument")
