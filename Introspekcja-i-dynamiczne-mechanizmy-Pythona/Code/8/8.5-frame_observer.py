import sys
import weakref


def diagnostics():
    frame = sys._getframe()
    try:
        if sys.version_info >= (3, 16):
            observer = weakref.ref(frame)
            assert observer() is frame
        else:
            name = frame.f_code.co_name
            assert name == "diagnostics"
    finally:
        del frame


diagnostics()
print("Zakończono ograniczoną obserwację ramki")
