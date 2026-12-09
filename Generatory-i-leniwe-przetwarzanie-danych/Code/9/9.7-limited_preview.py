def preview_numbers(values, limit):
    if type(limit) is not int:
        raise TypeError("Limit musi być int")
    if limit < 0:
        raise ValueError("Ujemny limit")
    iterator = iter(values)
    result = []
    for _ in range(limit):
        try:
            value = next(iterator)
        except StopIteration:
            return result, "exhausted"
        result.append(value)
    return result, "limit"

print(preview_numbers([10, 20], 2))
print(preview_numbers([10, 20], 3))
