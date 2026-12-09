def report_order(label, /, *, available, required=3):
    print(f"{label}: różnica {available - required}.")


report_order("A", available=7, requierd=4)
