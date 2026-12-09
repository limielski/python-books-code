codes = {"A", "B"}
print(sorted(codes.union(["B", "C"])))
print(sorted(codes.intersection(["B", "C"])))
print(codes <= {"A", "B"}, codes < {"A", "B"}, codes < {"A", "B", "C"})
print(codes.isdisjoint(["C", "D"]))

print(True == 1 == 1.0, hash(True) == hash(1) == hash(1.0))
lookup = {True: "stan"}
lookup[1] = "liczba"
lookup[1.0] = "odczyt"
print(len(lookup), lookup[True], lookup[1.0])
