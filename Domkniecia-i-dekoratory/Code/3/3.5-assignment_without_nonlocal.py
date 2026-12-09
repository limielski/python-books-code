def make_counter():
    count = 0

    def record():
        count += 1
        return count

    return record


try:
    make_counter()()
except UnboundLocalError:
    print("Błąd: brak nonlocal")
