def read_value(available, reading):
    if not available:
        return None
    return reading


missing = read_value(False, 0)
zero = read_value(True, 0)
print(missing is None)
print(zero is None)
print(f"Pomiar: {zero}")
