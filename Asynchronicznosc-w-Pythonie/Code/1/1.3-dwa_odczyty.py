from time import perf_counter, sleep


def sequential(names, pause):
    trace = []
    for name in names:
        trace.append((name, "start"))
        pause(name)
        trace.append((name, "koniec"))
    return trace


def calibration(read_reference, read_sample):
    reference = read_reference()
    return read_sample(reference)


if __name__ == "__main__":
    calls = []
    trace = sequential(["A", "B"], calls.append)
    assert trace == [
        ("A", "start"), ("A", "koniec"),
        ("B", "start"), ("B", "koniec"),
    ]
    assert calls == ["A", "B"]
    empty = sequential([], calls.append)
    assert empty == [] and calls == ["A", "B"]
    measured = calibration(lambda: 4, lambda reference: 17 - reference)
    assert measured == 13

    start = perf_counter()
    sequential(["A", "B"], lambda name: sleep({"A": 0.02, "B": 0.03}[name]))
    print(f"Dwa odczyty: {perf_counter() - start:.3f} s")
