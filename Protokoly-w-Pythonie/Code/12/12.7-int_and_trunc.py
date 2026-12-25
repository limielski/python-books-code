import math
import sys
import warnings

class LegacyCount:
    def __trunc__(self):
        return 7

class Count(LegacyCount):
    def __int__(self):
        return self.__trunc__()

if not (int(Count()) == math.trunc(Count()) == 7):
    raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
if not (math.trunc(LegacyCount()) == 7):
    raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
with warnings.catch_warnings(record=True) as captured:
    warnings.simplefilter("always", DeprecationWarning)
    try:
        result = int(LegacyCount())
    except TypeError:
        if sys.version_info < (3, 14):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
    else:
        if not (sys.version_info < (3, 14) and result == 7):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
        if not (any(issubclass(w.category, DeprecationWarning) for w in captured)):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
print("OK")
