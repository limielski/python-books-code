from contextlib import ExitStack
import sys


class Resource:
    def __init__(self):
        self.trace = []

    def open(self):
        self.trace.append("open")
        return self

    def close(self, *exc):
        self.trace.append("close")

    __enter__ = property(lambda self: self.open)
    __exit__ = property(lambda self: self.close)


r = Resource()
with r:
    pass
if r.trace != ["open", "close"]:
    raise RuntimeError("Niepełny przebieg with")
r.trace.clear()
if sys.version_info >= (3, 15):
    with ExitStack() as stack:
        entered = stack.enter_context(r)
else:
    with r as entered:
        pass
if entered is not r or r.trace != ["open", "close"]:
    raise RuntimeError("Niepoprawna obsługa zasobu")
print("OK")
