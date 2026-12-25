from contextlib import ExitStack
import sys
trace = []
class Resource:
    def open(self):
        trace.append("open")
        return self
    def close(self, *exc):
        trace.append("close")
    __enter__ = property(lambda self: self.open)
    __exit__ = property(lambda self: self.close)

class Portable(Resource):
    def __enter__(self):
        return self.open()
    def __exit__(self, *exc):
        return self.close(*exc)

cls = Resource if sys.version_info >= (3, 15) else Portable
with ExitStack() as stack:
    stack.enter_context(cls())
if trace != ["open", "close"]:
    raise AssertionError("Błędna kolejność otwarcia i zamknięcia")
print("OK")
