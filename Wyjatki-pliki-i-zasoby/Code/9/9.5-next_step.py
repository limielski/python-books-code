import json


def step(state, value):
    state["count"] += 1
    state["total"] += value


original = {"count": 2, "total": 10}
restored = json.loads(json.dumps(original))
assert original == restored and original is not restored
step(original, 3)
step(restored, 3)
print("Same next state:", original == restored)
step(original, 5)
step(restored, 5)
print("Same second state:", original == restored)
print(restored)
