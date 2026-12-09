def batches(seen):
    seen.append("A")
    yield [12, 18]
    seen.append("B")
    yield [23]


seen = []
readings = (*(value for batch in batches(seen) for value in batch),)
assert readings == (12, 18, 23)
assert seen == ["A", "B"]
print("Krotka po utworzeniu:", readings, seen)

seen = []
stream = (value for batch in batches(seen) for value in batch)
assert seen == []
print("Strumień po utworzeniu:", seen)

first = next(stream)
assert first == 12 and seen == ["A"]
print("Pierwszy wynik:", first, seen)

remaining = list(stream)
assert remaining == [18, 23] and seen == ["A", "B"]
print("Pozostałe wyniki:", remaining, seen)
