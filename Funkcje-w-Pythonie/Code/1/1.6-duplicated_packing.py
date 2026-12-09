batch_cost = 3
stock = 6
packed = 0

for attempt in range(3):
    if stock < batch_cost:
        break
    stock -= batch_cost
    packed += 1

assert packed == 2
assert stock == 0
print(f"Partie: {packed}, zapas: {stock}")

batch_cost = 3
stock = 6
packed = 0

for attempt in range(3):
    if stock < batch_cost:
        break
    stock -= batch_cost
    packed += 1

assert packed == 2
assert stock == 0
print(f"Partie: {packed}, zapas: {stock}")
