def next_reading(state):
    state["count"] += 1
    state["total"] += 3


first = {"count": 2, "total": 10}
second = {"count": 2, "total": 20}
next_reading(first)
next_reading(second)
print("Same count:", first["count"] == second["count"])
print("Same total:", first["total"] == second["total"])
print(first, second)
