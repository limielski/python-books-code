import json

state = {"measurements": [4, 6]}
alias = state
document = json.dumps(state)
state["measurements"].append(8)
restored = json.loads(document)

print("Alias:", alias["measurements"])
print("Saved:", restored["measurements"])
print("Independent:", restored is not state)
