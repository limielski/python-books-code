def concatenate(sources):
    for source in sources:
        yield from source

print(list(concatenate([[1, 2], [], [3, 4]])))
