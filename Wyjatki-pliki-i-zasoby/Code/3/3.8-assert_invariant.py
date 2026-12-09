def split(total, left):
    if not 0 <= left <= total:
        raise ValueError("invalid split")
    right = total - left
    assert left + right == total
    return left, right


print(split(10, 4))
try:
    split(10, 12)
except ValueError:
    print("Invalid request")
