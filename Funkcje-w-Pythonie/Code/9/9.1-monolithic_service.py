pending = 11
served = 0
performed = 0

for step in range(3):
    if pending == 0:
        break
    count = min(pending, 3)
    pending -= count
    served += count
    performed += 1

print(pending, served, performed)
