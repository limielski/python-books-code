import random

first = random.Random(17)
second = random.Random(17)

a = first.randint(1, 6)
b = first.randint(1, 6)

skipped = second.randint(1, 6)
next_value = second.randint(1, 6)

print("Zgodność pierwszych odczytów:", a == skipped)
print("Zgodność drugich odczytów:", b == next_value)

restart = random.Random(17)
print("Powrót do początku:", a == restart.randint(1, 6))
