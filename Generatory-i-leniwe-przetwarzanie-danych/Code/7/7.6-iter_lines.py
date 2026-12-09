def iter_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.removesuffix("\n")
