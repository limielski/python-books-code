morning = {"A", "B", "C"}
evening = {"B", "C", "D"}
print(sorted(morning | evening))
print(sorted(morning & evening))
print(sorted(morning - evening))
print(sorted(evening - morning))
print(sorted(morning ^ evening))
print(sorted(morning.union(["D", "E"])))
print(sorted(morning), sorted(evening))
