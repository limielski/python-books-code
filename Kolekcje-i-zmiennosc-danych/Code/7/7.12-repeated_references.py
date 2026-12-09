numbers = [0] * 2
numbers[0] = 9
print(numbers)

shared = [[]] * 2
shared[0].append("Z1")
print(shared[0] is shared[1], shared)

separate = [[] for station in range(2)]
separate[0].append("Z1")
print(separate[0] is separate[1], separate)

groups = dict.fromkeys(("A", "B"), [])
groups["A"].append("Z1")
print(groups)
