from inspect import (
    isasyncgen, isasyncgenfunction, isawaitable, iscoroutine,
    iscoroutinefunction, isgenerator, isgeneratorfunction,
)
from asyncio import run


def samples():
    yield 12


async def reading():
    return 12


async def changes():
    yield 12


async def inspect_async_generator():
    stream = changes()
    try:
        assert isasyncgen(stream)
        assert not isawaitable(stream)
    finally:
        await stream.aclose()


iterator = samples()
task = reading()
try:
    assert isgeneratorfunction(samples) and isgenerator(iterator)
    assert iscoroutinefunction(reading) and iscoroutine(task)
    assert isawaitable(task) and not iscoroutinefunction(task)
    assert isasyncgenfunction(changes) and not iscoroutinefunction(changes)
finally:
    iterator.close()
    task.close()
run(inspect_async_generator())
print("Funkcje tworzące i utworzone obiekty rozpoznano oddzielnie")
