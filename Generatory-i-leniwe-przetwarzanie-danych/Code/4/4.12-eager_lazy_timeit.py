from timeit import repeat

def eager():
    return sum([x * x for x in range(10_000)])

def lazy():
    return sum(x * x for x in range(10_000))

assert eager() == lazy()
for fn in (eager, lazy):
    samples = repeat(fn, number=10, repeat=5)
    print(fn.__name__, min(samples) / 10)
