import random

first = random.Random(17)
second = random.Random(17)

for step in range(1, 4):
    left = first.randint(1, 3)
    right = second.randint(1, 3)
    print(f"Próba {step}: zgodność = {left == right}")
