def regular(pending: int) -> int:
    return 3


def adaptive(pending: int) -> int:
    if pending >= 6:
        return 5
    return 2


def serve(pending: int, capacity: int) -> int:
    return min(pending, capacity)


print(serve(11, regular(11)))
print(serve(11, adaptive(11)))
print(serve(2, adaptive(2)))
