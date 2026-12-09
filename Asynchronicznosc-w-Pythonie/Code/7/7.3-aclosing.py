import asyncio
from contextlib import aclosing

async def stream():
    try:
        yield 1
        yield 2
    finally:
        print("zamknieto")

async def main():
    async with aclosing(stream()) as source:
        async for value in source:
            print(value)
            break

asyncio.run(main())
