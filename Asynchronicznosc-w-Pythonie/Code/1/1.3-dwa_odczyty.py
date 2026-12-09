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
    assert sequential(["A", "B"], calls.append) == [
        ("A", "start"), ("A", "koniec"),
        ("B", "start"), ("B", "koniec"),
    ]
    assert calls == ["A", "B"]
    assert sequential([], calls.append) == []
    assert calibration(lambda: 4, lambda reference: 17 - reference) == 13

    start = perf_counter()
    sequential(["A", "B"], lambda name: sleep({"A": 0.02, "B": 0.03}[name]))
    print(f"Dwa odczyty: {perf_counter() - start:.3f} s")
