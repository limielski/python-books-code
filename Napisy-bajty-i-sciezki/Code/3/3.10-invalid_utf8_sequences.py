for raw in ("c0 af", "ed a0 80", "f4 90 80 80", "e2 82"):
    data = bytes.fromhex(raw)
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        print(raw, "odrzucono")
