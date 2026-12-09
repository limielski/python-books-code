import sys


class Settings:
    label = "pierwsza"
    locals()["label"] = "druga"


def demonstration():
    sample = 1
    snapshot = locals()
    another = locals()
    assert snapshot is not another
    snapshot["sample"] = 2
    assert sample == 1 and another["sample"] == 1

    frame = sys._getframe()
    try:
        frame.f_locals["sample"] = 3
        assert sample == 3
        assert snapshot["sample"] == 2
        print("Migawka, druga migawka, aktualna wartość:",
              snapshot["sample"], another["sample"], sample)
    finally:
        del frame


assert locals() is globals()
assert Settings.label == "druga"
demonstration()
