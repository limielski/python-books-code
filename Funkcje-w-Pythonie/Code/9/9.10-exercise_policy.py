def regular(pending: int) -> int:
    return 3


def adaptive(pending: int) -> int:
    if pending >= 6:
        return 5
    return 2


def serve(pending: int, capacity: int) -> int:
    return min(pending, capacity)


def simulate(pending, *, cycles, policy=regular):
    served = 0
    performed = 0
    for step in range(cycles):
        if pending == 0:
            break
        count = serve(pending, policy(pending))
        pending -= count
        served += count
        performed += 1
    return pending, served, performed


def low_capacity(pending):
    return 1


print(simulate(5, cycles=3, policy=low_capacity))
print(simulate(5, cycles=3, policy=regular))
