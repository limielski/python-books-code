from functools import partial


def charged(units, allowance):
    return max(0, units - allowance)


def reduced_by_hand(units):
    return charged(units, allowance=5)


def run(units, rule):
    return rule(units)


reduced = partial(charged, allowance=5)
print(run(8, reduced_by_hand), run(8, reduced))
print(reduced(8, allowance=2))
