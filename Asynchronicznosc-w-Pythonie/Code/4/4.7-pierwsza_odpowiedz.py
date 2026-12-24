import asyncio


async def read(ready, value):
    await ready.wait()
    return value


async def first_response():
    async with asyncio.TaskGroup() as group:
        slow, fast = asyncio.Event(), asyncio.Event()
        a = group.create_task(read(slow, 17))
        b = group.create_task(read(fast, 17))
        fast.set()
        done, pending = await asyncio.wait(
            [a, b], return_when=asyncio.FIRST_COMPLETED
        )
        for task in pending:
            task.cancel()
        results = [task.result() for task in done]

    assert done == {b} and pending == {a}
    assert results == [17]
    assert a.cancelled()


if __name__ == "__main__":
    asyncio.run(first_response())
