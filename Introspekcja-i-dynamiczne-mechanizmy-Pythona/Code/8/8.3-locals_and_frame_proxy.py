import sys


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 8.3")


class Settings:
    label = "pierwsza"
    locals()["label"] = "druga"


def demonstration():
    sample = 1
    snapshot = locals()
    another = locals()
    check(snapshot is not another)
    snapshot["sample"] = 2
    check(sample == 1 and another["sample"] == 1)

    frame = sys._getframe()
    try:
        frame.f_locals["sample"] = 3
        check(sample == 3)
        check(snapshot["sample"] == 2)
        print("Migawka, druga migawka, aktualna wartość:",
              snapshot["sample"], another["sample"], sample)
    finally:
        del frame


check(locals() is globals())
check(Settings.label == "druga")
demonstration()
