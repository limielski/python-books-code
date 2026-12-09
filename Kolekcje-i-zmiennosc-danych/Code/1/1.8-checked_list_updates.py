def append_reading(journal, value):
    journal.append(value)


def remove_at(journal, position):
    if 0 <= position < len(journal):
        return journal.pop(position)
    return None


def replace_at(journal, position, value):
    if 0 <= position < len(journal):
        journal[position] = value
        return True
    return False


journal = [12, 12, 9]
append_reading(journal, 8)
print(journal)
print("Wyjęto:", remove_at(journal, 0), "pozostało:", journal)
print("Zastąpiono:", replace_at(journal, 0, 10), "stan:", journal)
print("Odmowy:", remove_at(journal, -1), replace_at(journal, len(journal), 0))
print(journal)
