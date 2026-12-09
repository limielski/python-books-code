from contextlib import ExitStack, contextmanager


class Session:
    @property
    def __enter__(self):
        return lambda: "ready"

    @property
    def __exit__(self):
        def finish(*exc):
            print("Exit")
            return False
        return finish


# Works in all three stable versions.
with Session() as value:
    print("With:", value)

# New support for arbitrary descriptors in 3.15.
try:
    with ExitStack() as stack:
        value = stack.enter_context(Session())
        print("Stack:", value)
except TypeError:
    print("Stack: TypeError")

@contextmanager
def adapted(cm):
    with cm as value:
        yield value


with ExitStack() as stack:
    value = stack.enter_context(adapted(Session()))
    print("Adapted:", value)
