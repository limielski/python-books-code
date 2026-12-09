def compare(arrangement, other):
    if len(arrangement) != len(other):
        return None

    differences = []
    for position, (left, right) in enumerate(zip(arrangement, other, strict=True)):
        if left != right:
            differences.append(position)
    return differences


before = [("termometr", True), ("termometr", False)]
after = [("termometr", False), ("termometr", False)]
print(compare(before, after))
print(compare(before, before))
print(compare([], []))
print(compare(before, after[:1]))
print(compare(before[:1], after))
