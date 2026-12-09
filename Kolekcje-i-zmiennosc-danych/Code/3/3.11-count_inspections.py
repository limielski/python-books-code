from collections import Counter


history = ["A", "B", "A", "C", "A", "B"]
distinct = set(history)
counts = Counter(history)

print(sorted(distinct))
print(sorted(counts.items()))
print("Liczba zgłoszeń A:", counts["A"])
print("Brakujące X:", counts["X"], "X" in counts)
print("Dwa najczęstsze:", counts.most_common(2))
