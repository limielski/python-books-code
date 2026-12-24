from functools import partial
import sys
import warnings


def signal(owner, *, level):
    return owner.name, level


class Panel:
    name = "test"
    alarm = partial(signal, level=2)
    explicit = staticmethod(partial(signal, level=2))


panel = Panel()
if sys.version_info >= (3, 14):
    result = panel.alarm()
else:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        result = panel.alarm(panel)
explicit = panel.explicit(panel)
if result != ("test", 2) or result != explicit:
    raise RuntimeError("Nieoczekiwany wynik wywołania")
print("OK")
