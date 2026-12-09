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


def stopped(pending):
    return 0


assert serve(2, 3) == 2
assert adaptive(6) == 5
assert adaptive(5) == 2
assert simulate(11, cycles=3) == (2, 9, 3)
assert simulate(11, cycles=3, policy=adaptive) == (0, 11, 3)
assert simulate(2, cycles=3) == (0, 2, 1)
assert simulate(0, cycles=3) == (0, 0, 0)
assert simulate(11, cycles=0) == (11, 0, 0)
assert simulate(11, cycles=3, policy=stopped) == (11, 0, 3)
for initial in range(12):
    pending, served, performed = simulate(
        initial, cycles=3, policy=adaptive
    )
    assert pending + served == initial
    assert 0 <= performed <= 3
    assert pending >= 0 and served >= 0
print("Sprawdzenia: OK")
