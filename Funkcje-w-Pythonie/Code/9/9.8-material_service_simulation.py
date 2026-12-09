def cycle(pending, stock, capacity_rule, refill_rule):
    capacity = capacity_rule(pending)
    served = min(pending, stock, capacity)
    pending -= served
    stock -= served
    if pending > 0 and stock > 0:
        stock = refill_rule(stock)
    return pending, stock


def simulate(pending, stock, limit, capacity_rule, refill_rule):
    done = 0
    while pending > 0 and stock > 0 and done < limit:
        pending, stock = cycle(pending, stock, capacity_rule, refill_rule)
        done += 1
    return pending, stock, done


def regular(pending):
    print("Reguła obsługi dla", pending)
    return 3


def refill(stock):
    print("Reguła uzupełnienia dla", stock)
    return min(6, stock + 1)


def report(pending, stock, done):
    print(f"Pozostało: {pending}. Materiał: {stock}. Cykle: {done}.")


result = simulate(7, 4, 3, regular, refill)
report(*result)
