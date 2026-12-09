import asyncio
import inspect
from contextlib import asynccontextmanager


@asynccontextmanager
async def session():
    print("Enter")
    try:
        yield
    finally:
        print("Exit")


@session()
async def readings():
    print("Body")
    await asyncio.sleep(0)
    yield 12


async def portable_readings():
    async with session():
        print("Body")
        await asyncio.sleep(0)
        yield 12


async def main():
    for factory in (readings, portable_readings):
        print(factory.__name__)
        values = factory()
        print("Created")
        if inspect.isawaitable(values):
            try:
                await values
            except TypeError:
                print("Cannot await an async generator")
        else:
            print([value async for value in values])


asyncio.run(main())
