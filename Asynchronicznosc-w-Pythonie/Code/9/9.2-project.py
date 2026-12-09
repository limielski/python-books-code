import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def connection():
    print("otwarto")
    try:
        yield
    finally:
        print("zamknieto")

async def read(available):
    gate = asyncio.Event()
    if available:
        gate.set()
    try:
        async with asyncio.timeout(0):
            await gate.wait()
        return "OK"
    except TimeoutError:
        return "BRAK"

async def main():
    async with connection():
        async with asyncio.TaskGroup() as group:
            a = group.create_task(read(True))
            b = group.create_task(read(False))
        print(a.result(), b.result())

asyncio.run(main())
