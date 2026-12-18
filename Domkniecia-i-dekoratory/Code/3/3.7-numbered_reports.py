def make_reporter(label, emit):
    successes = 0

    def report(read):
        nonlocal successes
        emit("START")
        text = f"{label} {successes + 1}: {read()}"
        emit("KONIEC")
        successes += 1
        return text

    def count():
        return successes

    return report, count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    log = []
    a, count_a = make_reporter("Północ", log.append)
    b, count_b = make_reporter("Północ", log.append)
    assert a is not b and log == []
    data = [42]
    read = lambda: data[0]
    text = a(read)
    assert text == "Północ 1: 42"
    data[0] = 43
    text = a(read)
    assert text == "Północ 2: 43"
    text = b(read)
    assert text == "Północ 1: 43"
    try:
        a(lambda: data[8])
    except IndexError:
        assert count_a() == 2 and count_b() == 1
    else:
        raise AssertionError("licznik nie może uznać błędu za sukces")
    text = a(read)
    assert text == "Północ 3: 43"

    def reject_end(message):
        if message == "KONIEC":
            raise OSError("odbiorca nie przyjął końca")

    c, count_c = make_reporter("Północ", reject_end)
    try:
        c(read)
    except OSError:
        assert count_c() == 0
    else:
        raise AssertionError("oczekiwano błędu odbiorcy")
    print("E05–E06 OK")
