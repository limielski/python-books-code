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


async def main():
    stream = changes()
    def state():
        return observe(stream, "ag_state", inspect.getasyncgenstate)

    try:
        assert state() == "AGEN_CREATED"
        assert await anext(stream) == 12
        assert state() == "AGEN_SUSPENDED"
    finally:
        await stream.aclose()
    assert state() == "AGEN_CLOSED"


iterator = samples()
coroutine = reading()
try:
    assert observe(iterator, "gi_state", inspect.getgeneratorstate) == "GEN_CREATED"
    assert next(iterator) == 12
    assert observe(iterator, "gi_state", inspect.getgeneratorstate) == "GEN_SUSPENDED"
    assert observe(coroutine, "cr_state", inspect.getcoroutinestate) == "CORO_CREATED"
finally:
    iterator.close()
    coroutine.close()

assert observe(iterator, "gi_state", inspect.getgeneratorstate) == "GEN_CLOSED"
assert observe(coroutine, "cr_state", inspect.getcoroutinestate) == "CORO_CLOSED"
asyncio.run(main())
print("Obserwacja stanu nie pobrała żadnego dodatkowego elementu")
