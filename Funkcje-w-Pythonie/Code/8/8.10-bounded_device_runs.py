def step(energy, cost, added):
    after_use = max(0, energy - cost)
    if after_use == 0:
        return 0
    return min(6, after_use + added)


def run_loop(energy, limit, cost, added):
    done = 0
    while energy > 0 and done < limit:
        energy = step(energy, cost, added)
        done += 1
    return energy, done


def run_recursive(energy, limit, cost, added):
    if energy == 0 or limit == 0:
        return energy, 0
    next_energy = step(energy, cost, added)
    final, done = run_recursive(next_energy, limit - 1, cost, added)
    return final, done + 1


print(run_loop(4, 3, 3, 2), run_recursive(4, 3, 3, 2))
print(run_loop(0, 3, 3, 2), run_recursive(0, 3, 3, 2))
print(run_loop(4, 0, 3, 2), run_recursive(4, 0, 3, 2))
print(run_loop(4, 3, 2, 2), run_recursive(4, 3, 2, 2))
