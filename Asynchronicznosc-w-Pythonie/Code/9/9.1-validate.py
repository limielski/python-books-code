def plan(names):
    if len(set(names)) != len(names):
        raise ValueError("powtorzona nazwa")
    return dict.fromkeys(names, "oczekuje")

print(plan(["A", "B"]))
try:
    plan(["A", "A"])
except ValueError:
    print("odrzucono")
