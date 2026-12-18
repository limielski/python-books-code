from itertools import cycle, islice


def stations(seen):
    for name in ("A", "B", "C"):
        seen.append(name)
        yield name


seen = []
stream = cycle(stations(seen))
assert seen == []

first = list(islice(stream, 2))
assert first == ["A", "B"] and seen == ["A", "B"]
print("Pierwsze dwa:", first, "Pobrano ze źródła:", seen)

following = list(islice(stream, 5))
assert following == ["C", "A", "B", "C", "A"]
assert seen == ["A", "B", "C"]
print("Następne pięć:", following, "Pobrano ze źródła:", seen)

empty = list(islice(cycle(()), 3))
assert empty == []
