from inspect import (
    isasyncgen, isasyncgenfunction, isawaitable, iscoroutine,
    iscoroutinefunction, isgenerator, isgeneratorfunction,
)
from asyncio import run


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 6.5")


def samples():
    yield 12


async def reading():
    return 12


async def changes():
    yield 12


async def inspect_async_generator():
    stream = changes()
    try:
        check(isasyncgen(stream))
        check(not isawaitable(stream))
    finally:
        await stream.aclose()


iterator = samples()
task = reading()
try:
    check(isgeneratorfunction(samples) and isgenerator(iterator))
    check(iscoroutinefunction(reading) and iscoroutine(task))
    check(isawaitable(task) and not iscoroutinefunction(task))
    check(isasyncgenfunction(changes) and not iscoroutinefunction(changes))
finally:
    iterator.close()
    task.close()
run(inspect_async_generator())
print("Funkcje tworzące i utworzone obiekty rozpoznano oddzielnie")
