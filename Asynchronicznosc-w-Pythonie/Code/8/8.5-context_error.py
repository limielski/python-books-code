import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def link():
    print("otwarto")
    try:
        yield
    finally:
        await asyncio.sleep(0)
        print("zamknieto")

async def worker(started):
    async with link():
        started.set()
        await asyncio.Event().wait()

async def main():
    try:
        async with link():
            raise ValueError("blad")
    except ValueError:
        print("blad")
    started = asyncio.Event()
    task = asyncio.create_task(worker(started))
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("anulowano")

asyncio.run(main())
