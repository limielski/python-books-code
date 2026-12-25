import asyncio
import inspect
import sys


def samples():
    yield 12


async def reading():
    return 12


async def changes():
    yield 12


def observe(obj, state_attr, fallback):
    if sys.version_info >= (3, 15):
        return getattr(obj, state_attr)
    return fallback(obj)


def check_state(actual, expected):
    if actual != expected:
        raise AssertionError(f"Stan {actual}, oczekiwano {expected}")


async def main():
    stream = changes()

    def state():
        return observe(stream, "ag_state", inspect.getasyncgenstate)

    try:
        check_state(state(), "AGEN_CREATED")
        first = await anext(stream)
        if first != 12:
            raise AssertionError("Niewłaściwa próbka asynchroniczna")
        check_state(state(), "AGEN_SUSPENDED")
    finally:
        await stream.aclose()
    check_state(state(), "AGEN_CLOSED")


iterator = samples()
coroutine = reading()
try:
    state = observe(iterator, "gi_state", inspect.getgeneratorstate)
    check_state(state, "GEN_CREATED")
    first = next(iterator)
    if first != 12:
        raise AssertionError("Niewłaściwa próbka")
    state = observe(iterator, "gi_state", inspect.getgeneratorstate)
    check_state(state, "GEN_SUSPENDED")
    state = observe(coroutine, "cr_state", inspect.getcoroutinestate)
    check_state(state, "CORO_CREATED")
finally:
    iterator.close()
    coroutine.close()

state = observe(iterator, "gi_state", inspect.getgeneratorstate)
check_state(state, "GEN_CLOSED")
state = observe(coroutine, "cr_state", inspect.getcoroutinestate)
check_state(state, "CORO_CLOSED")
asyncio.run(main())
print("Obserwacja stanu nie pobrała żadnego dodatkowego elementu")
