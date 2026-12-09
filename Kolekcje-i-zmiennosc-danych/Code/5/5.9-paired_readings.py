morning = [12, 15, 12]
evening = [15, 12, 12]
for number, (first, second) in enumerate(
        zip(morning, evening, strict=True), start=1):
    print(number, second - first)
pairs = [(12, 15), (15, 12), (12, 12)]
firsts, seconds = zip(*pairs)
print(firsts, seconds)
