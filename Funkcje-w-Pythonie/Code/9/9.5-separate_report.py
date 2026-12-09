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


def report(pending, served, performed):
    print(f"Pozostało: {pending} | obsłużono: {served}")
    print(f"Cykle: {performed}")


result = simulate(11, cycles=3, policy=adaptive)
report(*result)
