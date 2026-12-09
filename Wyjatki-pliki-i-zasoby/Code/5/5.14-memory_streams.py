from contextlib import nullcontext
from io import BytesIO, StringIO


def collect(source=None):
    if source is None:
        context = StringIO("Odczyt: 4\n")
    else:
        context = nullcontext(source)
    with context as stream:
        result = stream.read()
    return result, stream.closed


borrowed = StringIO("Raport\n")
print(collect())
print(collect(borrowed))
borrowed.close()

with BytesIO() as raw:
    raw.write("żółty".encode("utf-8"))
    print(raw.getvalue().decode("utf-8"))
print(raw.closed)
