def search_cost(values, target):
    comparisons = 0
    for value in values:
        comparisons += 1
        if value == target:
            return True, comparisons
    return False, comparisons


for size in [4, 8, 16]:
    values = list(range(size))
    print(size, search_cost(values, 0),
          search_cost(values, -1))
