from collections import deque


pending = deque(["A", "B"])
print("Obsłużono:", pending.popleft())
pending.append("C")

while pending:
    print("Obsłużono:", pending.popleft())

print("Pozostało:", len(pending))
