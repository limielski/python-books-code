total = 0
accepted = 0
for text in ("12", "brak", "0", "15"):
    try:
        value = int(text)
    except ValueError:
        print("Pominieto:", text)
        continue
    total += value
    accepted += 1
print(total, accepted)
