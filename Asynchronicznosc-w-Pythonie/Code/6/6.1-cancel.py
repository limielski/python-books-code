import asyncio

async def worker(started):
    try:
        started.set()
        await asyncio.Event().wait()
    finally:
        print("sprzatanie")

async def main():
    started = asyncio.Event()
    task = asyncio.create_task(worker(started))
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print(task.cancelled())

asyncio.run(main())
