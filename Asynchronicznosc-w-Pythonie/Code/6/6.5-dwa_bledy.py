import asyncio

async def main():
    started = asyncio.Event()
    seen = set()

    async def waiting():
        try:
            started.set()
            await asyncio.Event().wait()
        finally:
            raise OSError("zamknięcie")

    async def broken():
        await started.wait()
        raise ValueError("pomiar")

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(waiting())
            group.create_task(broken())
    except* ValueError:
        seen.add("pomiar")
    except* OSError:
        seen.add("zamknięcie")
    assert seen == {"pomiar", "zamknięcie"}

asyncio.run(main())
