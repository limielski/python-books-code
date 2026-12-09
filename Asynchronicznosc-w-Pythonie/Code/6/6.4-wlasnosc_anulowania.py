import asyncio


async def waiting(started, stop, trace):
    trace.append("otwarto")
    started.set()
    try:
        await stop.wait()
    finally:
        trace.append("zamknięto")


async def requested_cancel():
    started, stop = asyncio.Event(), asyncio.Event()
    trace = []
    async with asyncio.TaskGroup() as group:
        task = group.create_task(waiting(started, stop, trace))
        await started.wait()
        requested = task.cancel()
        assert requested
        assert not task.done()
    try:
        await task
    except asyncio.CancelledError:
        assert task.cancelled()
    return trace


async def losing_sibling():
    started, stop = asyncio.Event(), asyncio.Event()
    trace = []
    messages = []

    async def broken():
        await started.wait()
        raise ValueError("wadliwa próbka")

    try:
        async with asyncio.TaskGroup() as group:
            sibling = group.create_task(waiting(started, stop, trace))
            group.create_task(broken())
    except* ValueError as problems:
        messages.extend(str(error) for error in problems.exceptions)
    return trace, messages, sibling.cancelled()


async def early_group_exit(native):
    started, stop = asyncio.Event(), asyncio.Event()
    trace = []
    async with asyncio.TaskGroup() as group:
        task = group.create_task(waiting(started, stop, trace))
        await started.wait()
        if native:  # Python 3.15+
            group.cancel()
        else:  # Jawne anulowanie znanych dzieci.
            task.cancel()
    return trace, task.cancelled()


async def main():
    print(await requested_cancel())
    print(await losing_sibling())
    print(await early_group_exit(hasattr(asyncio.TaskGroup, "cancel")))


if __name__ == "__main__":
    asyncio.run(main())
