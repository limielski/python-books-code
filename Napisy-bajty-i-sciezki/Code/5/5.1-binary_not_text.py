data = bytes([0, 255, 128, 42])
try:
    print(data.decode("utf-8"))
except UnicodeDecodeError as exc:
    print("Błąd na pozycji:", exc.start)
