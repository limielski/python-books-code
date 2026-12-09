def split_cost(total, people):
    if people <= 0:
        raise ValueError("Liczba osób musi być dodatnia")
    return total / people
