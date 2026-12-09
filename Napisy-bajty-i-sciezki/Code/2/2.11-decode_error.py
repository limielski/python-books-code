data = b"OK\xff"

try:
    text = data.decode("utf-8")
except UnicodeDecodeError as exc:
    print(type(exc).__name__)
    print("Początek błędu:", exc.start)
