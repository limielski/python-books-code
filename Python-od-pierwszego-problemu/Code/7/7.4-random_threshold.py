import random

reading = random.randint(1, 6)
if reading >= 4:
    reaction = "Pomiar przyjęty."
else:
    reaction = "Odczyt poniżej progu."

print(f"Odczyt: {reading}")
print(reaction)
