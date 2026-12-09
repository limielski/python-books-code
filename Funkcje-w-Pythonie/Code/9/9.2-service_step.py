def serve(pending: int, capacity: int) -> int:
    return min(pending, capacity)


print(serve(11, 3))
print(serve(2, 3))
print(serve(0, 3))
