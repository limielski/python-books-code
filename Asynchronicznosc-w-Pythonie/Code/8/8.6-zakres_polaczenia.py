import asyncio
from contextlib import AsyncExitStack, asynccontextmanager


@asynccontextmanager
async def connection(name, trace, *, fail=False, closing=None, released=None):
    if fail:
        raise OSError(f"{name}: otwarcie")
    trace.append((name, "otwarto"))
    try:
        yield name
    finally:
        if closing is not None:
            closing.set()
            await released.wait()
        trace.append((name, "zamknięto"))


async def open_many(names, trace, unavailable=None):
    async with AsyncExitStack() as stack:
        handles = []
        for name in names:
            handle = await stack.enter_async_context(
                connection(name, trace, fail=name == unavailable)
            )
            handles.append(handle)
        return handles


async def cancelled_use(trace, *, twice=False):
    started, closing, released = asyncio.Event(), asyncio.Event(), asyncio.Event()

    async def work():
        async with connection("A", trace, closing=closing, released=released):
            started.set()
            await asyncio.Event().wait()

    async with asyncio.TaskGroup() as group:
        task = group.create_task(work())
        await started.wait()
        task.cancel()
        await closing.wait()
        if twice:
            task.cancel()
        released.set()
    return task.cancelled()


async def main():
    trace = []
    try:
        await open_many(["A", "B"], trace, unavailable="B")
    except OSError:
        print(trace)
    trace.clear()
    await cancelled_use(trace)
    print(trace)


if __name__ == "__main__":
    asyncio.run(main())
