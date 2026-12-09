def compose(raw, transform):
    return transform(raw) * 2


def base(raw):
    return raw + 2


print("Reading:", compose(40, base))
print("Alternative:", compose(40, abs))
