import asyncio

async def wait(ready):
    try:
        ready.set()
        await asyncio.Event().wait()
    finally:
        print("zamknieto")

async def fail(ready):
    await ready.wait()
    raise ValueError("blad")

async def main():
    ready = asyncio.Event()
    try:
        async with asyncio.TaskGroup() as group:
            task = group.create_task(wait(ready))
            group.create_task(fail(ready))
    except* ValueError as errors:
        print(len(errors.exceptions))
    print(task.cancelled())

asyncio.run(main())
