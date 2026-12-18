class Entry:
    def __init__(self, value: int):
        self.value = value

entries = [Entry(12)]
snapshot = tuple(entries)
entries[0].value = 20
entries.append(Entry(5))

assert len(snapshot) == 1
assert snapshot[0].value == 20
