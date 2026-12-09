import asyncio
from contextlib import asynccontextmanager, aclosing

@asynccontextmanager
async def link():
    print("open")
    try:
        yield
    finally:
        print("close")

@link()
async def stream():
    yield 1
    yield 2

async def main():
    async with aclosing(stream()) as source:
        async for item in source:
            print(item)
            break

asyncio.run(main())
