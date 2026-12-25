import sys
import warnings

with warnings.catch_warnings(record=True) as captured:
    warnings.simplefilter("always", DeprecationWarning)
    try:
        result = bool(NotImplemented)
    except TypeError:
        if sys.version_info < (3, 14):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
    else:
        if sys.version_info >= (3, 14):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
        if result is not True:
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
        if not (any(issubclass(w.category, DeprecationWarning) for w in captured)):
            raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
if NotImplemented is False:
    raise AssertionError("Nieoczekiwane zachowanie tej wersji Pythona")
print("OK")
