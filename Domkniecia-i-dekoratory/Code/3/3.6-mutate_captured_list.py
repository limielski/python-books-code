def make_journal():
    entries = []

    def add(entry):
        entries.append(entry)
        return len(entries)

    return add


write = make_journal()
print(write("analiza"))
print(write("kontrola"))
