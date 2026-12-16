def make_device(identifier, kind):
    return {"id": identifier, "kind": kind, "ready": False}


def mark_ready(devices, position):
    if not 0 <= position < len(devices):
        return False
    devices[position]["ready"] = True
    return True


devices = [make_device("M1", "termometr"), make_device("M2", "termometr")]
print("Pozycja poprawna:", mark_ready(devices, 1))
print(devices)
print("Odmowy:", mark_ready(devices, -1), mark_ready(devices, 2))
print("Próba pusta:", mark_ready([], 0))
print("Wspólny rekord:", devices[0] is devices[1])
