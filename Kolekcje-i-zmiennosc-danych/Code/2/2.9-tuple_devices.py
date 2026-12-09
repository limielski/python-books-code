devices = [("M1", "termometr", 12), ("M2", "termometr", 15)]
first, second = devices
identifier, kind, reading = first
print(f"{identifier} | {kind} | {reading}")

identifier, kind, reading = second
print(f"{identifier} | {kind} | {reading}")

print("Ten sam rodzaj:", first[1] == second[1])
print("Równe rekordy:", first == second)
