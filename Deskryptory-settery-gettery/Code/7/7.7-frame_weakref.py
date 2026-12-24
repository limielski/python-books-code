import inspect
import sys
import weakref


def observe():
    frame = inspect.currentframe()
    try:
        if frame is None:
            raise RuntimeError("Interpreter nie udostępnia ramki")
        if sys.version_info >= (3, 16):
            ref = weakref.ref(frame)
            if ref() is not frame:
                raise RuntimeError("Nieoczekiwana ramka")
        else:
            try:
                weakref.ref(frame)
            except TypeError:
                pass
            else:
                raise RuntimeError("Ramka niespodziewanie obsługuje słabe referencje")
            summary = frame.f_code.co_name
            if summary != "observe":
                raise RuntimeError("Nieoczekiwana nazwa funkcji")
    finally:
        del frame


observe()
print("OK")
