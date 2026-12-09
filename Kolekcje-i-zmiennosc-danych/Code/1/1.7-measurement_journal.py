def make_journal():
    return []


def show(journal):
    print("Odczyty:", journal, "| liczba:", len(journal))


first = make_journal()
second = make_journal()
show(first)

first.append(12)
show(first)
first.append(12)
first.append(9)
show(first)

alias = first
same_values = [12, 12, 9]
print(alias is first, same_values == first, same_values is first)
print("Drugi dziennik:", second)
