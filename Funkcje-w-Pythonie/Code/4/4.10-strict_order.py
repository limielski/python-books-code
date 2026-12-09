def report_order(label, /, *, available, required=3):
    remainder = available - required
    print(f"{label}: różnica {remainder}.")


report_order("A", available=7)
report_order("B", required=4, available=7)
report_order("C", available=3)
