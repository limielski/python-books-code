def count_checks(values):
    checks = 0
    for first in values:
        for second in values:
            checks += 1
    return checks


for size in [4, 8, 16]:
    print(size, count_checks(list(range(size))))
