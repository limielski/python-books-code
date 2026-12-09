import asyncio


class AsyncChannel:
    def __init__(self):
        self.started = asyncio.Event()
        self.released = asyncio.Event()
        self.closed = False
        self.queue = asyncio.Queue()

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, traceback):
        self.closed = True
        self.released.set()
        return False

    def __aiter__(self):
        return self

    async def __anext__(self):
        self.started.set()
        item = await self.queue.get()
        if isinstance(item, Exception):
            raise item
        if item is None:
            raise StopAsyncIteration
        return item


async def collect(channel):
    async with channel:
        return [value async for value in channel]


async def main():
    finite = AsyncChannel()
    for value in (8, 13, None):
        finite.queue.put_nowait(value)
    assert await collect(finite) == [8, 13]
    assert finite.closed

    broken = AsyncChannel()
    broken.queue.put_nowait(ValueError("Uszkodzony odczyt"))
    try:
        await collect(broken)
    except ValueError:
        assert broken.closed
    else:
        raise AssertionError("Błąd odczytu został stłumiony")

    pending = AsyncChannel()
    task = asyncio.create_task(collect(pending))
    await pending.started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        assert pending.released.is_set()
        print("Anulowanie dotarło do klienta, kanał zamknięty")
    else:
        raise AssertionError("Anulowanie zostało stłumione")


asyncio.run(main())
