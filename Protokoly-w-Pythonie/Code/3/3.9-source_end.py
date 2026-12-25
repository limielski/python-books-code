import sys
def source():
    yield 1
    yield 2

def reader():
    values = iter(source())
    def read():
        try:
            return next(values)
        except StopIteration:
            raise EOFError from None
    return read

def portable(read):
    while True:
        try:
            value = read()
        except EOFError:
            return
        yield value

read = reader()
if sys.version_info >= (3, 16):
    result = list(iter(read, stop_exception=EOFError))
else:
    result = list(portable(read))
if result != [1, 2]:
    raise AssertionError("Niepoprawna sekwencja")
print("OK")
