from contextlib import contextmanager


@contextmanager
def session():
    print("Enter")
    try:
        yield
    finally:
        print("Exit")


@session()
def readings():
    print("Body")
    yield 12
    yield 15


def portable_readings():
    with session():
        print("Body")
        yield 12
        yield 15


for factory in (readings, portable_readings):
    print(factory.__name__)
    values = factory()
    print("Created")
    print(list(values))
