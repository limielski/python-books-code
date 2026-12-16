samples = ["A", "B", "A"]
samples.append("C")
samples[1] = "D"
removed = samples.pop(0)
assert removed == "A"
assert samples == ["D", "A", "C"]
print(removed)
print(samples)
print(samples[-2:])
