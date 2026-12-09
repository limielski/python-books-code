import asyncio

async def worker(ready):
    try:
        ready.set()
        await asyncio.Event().wait()
    except asyncio.CancelledError:
        await asyncio.sleep(0)
        print("zamknieto")
        raise

async def main():
    ready = asyncio.Event()
    task = asyncio.create_task(worker(ready))
    await ready.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("anulowano")

asyncio.run(main())
