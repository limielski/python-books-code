import sys
import weakref


def diagnostics():
    frame = sys._getframe()
    try:
        if sys.version_info >= (3, 16):
            observer = weakref.ref(frame)
            if not (observer() is frame):
                raise AssertionError("Nieoczekiwany wynik próby 8.5")
        else:
            name = frame.f_code.co_name
            if not (name == "diagnostics"):
                raise AssertionError("Nieoczekiwany wynik próby 8.5")
    finally:
        del frame


diagnostics()
print("Zakończono ograniczoną obserwację ramki")
