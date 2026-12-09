def read(text, seen):
    try:
        return int(text)
    except ValueError as error:
        seen.append(error)
        print("Read failed")
        raise


seen = []
try:
    read("brak", seen)
except ValueError as error:
    print("Same exception:", error is seen[0])
    print(type(error).__name__)
