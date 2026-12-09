print("A: start")


def base(raw):
    return raw + 2


def reading(raw):
    from cycle_b import adjust

    return adjust(raw)


print("A: ready")
