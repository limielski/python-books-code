for report in ("FF 00", "ff00", "f", "gg"):
    try:
        print(report, bytes.fromhex(report).hex())
    except ValueError:
        print(report, "niepoprawny zapis")
