from t7r04_lab.pomiar.north import adjust
from t7r04_lab.pomiar import north

offset = 100


def local_reading():
    adjust = "local"
    return adjust


print("Local:", local_reading())
print("Global:", adjust(40))
saved = adjust
adjust = "script"
print("Rebound:", adjust)
print("Original:", north.adjust(40))
print("Same:", saved is north.adjust)
