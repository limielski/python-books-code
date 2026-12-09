def batches(seen):
    seen.append("A")
    yield [12, 18]
    seen.append("B")
    yield [23]


seen = []
stream = (*batch for batch in batches(seen))
assert seen == []
print("Strumień po utworzeniu:", seen)

first = next(stream)
assert first == 12 and seen == ["A"]
print("Pierwszy wynik:", first, seen)

remaining = list(stream)
assert remaining == [18, 23] and seen == ["A", "B"]
print("Pozostałe wyniki:", remaining, seen)
