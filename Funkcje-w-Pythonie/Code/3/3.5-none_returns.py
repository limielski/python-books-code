def announce() -> None:
    print("Kontrola")


def stop_early() -> None:
    return


def explicit_none() -> None:
    return None


print(announce() is None)
print(stop_early() is None)
print(explicit_none() is None)
