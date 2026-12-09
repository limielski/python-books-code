import sys


def measure():
    import t7r02_probe
    return t7r02_probe.read()


print("Before call:", "t7r02_probe" in sys.modules)
print("Reading:", measure())
print("After call:", "t7r02_probe" in sys.modules)
