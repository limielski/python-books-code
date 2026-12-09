def count_warnings(path):
    count = 0
    with path.open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.startswith("WARN "):
                count += 1
    return count
