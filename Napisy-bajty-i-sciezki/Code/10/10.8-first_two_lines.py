def first_two(path):
    result = []
    with path.open("r", encoding="utf-8", newline=None) as stream:
        for _ in range(2):
            line = next(stream, None)
            if line is None:
                break
            result.append(line)
    return result
