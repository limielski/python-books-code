import asyncio


async def messages(values):
    for value in values:
        yield value


async def collect(values):
    queue = asyncio.Queue(maxsize=1)
    received = []

    async def produce():
        async for message in messages(values):
            await queue.put(message)
        queue.shutdown()

    async def consume():
        while True:
            try:
                message = await queue.get()
            except asyncio.QueueShutDown:
                return
            try:
                received.append(message)
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as group:
        producer = group.create_task(produce())
        group.create_task(consume())
        await producer
        await queue.join()
    return received


async def backpressure():
    queue = asyncio.Queue(maxsize=1)
    started = asyncio.Event()
    await queue.put("A")

    async def produce():
        started.set()
        await queue.put("B")

    async with asyncio.TaskGroup() as group:
        producer = group.create_task(produce())
        await started.wait()
        assert queue.full()
        assert not producer.done()
        first = queue.get_nowait()
        queue.task_done()
    second = queue.get_nowait()
    queue.task_done()
    queue.shutdown()
    await queue.join()
    return first, second


async def main():
    print(await collect(["A", "", "B"]))
    print(await collect([]))
    print(await backpressure())


if __name__ == "__main__":
    asyncio.run(main())
