import asyncio


class AsyncChannel:
    def __init__(self):
        self.started = asyncio.Event()
        self.released = asyncio.Event()
        self.closed = False
        self.queue = asyncio.Queue()

    async def __aenter__(self):
        if self.closed:
            raise RuntimeError("Kanał jest zamknięty")
        return self

    async def __aexit__(self, exc_type, exc, traceback):
        self.closed = True
        self.released.set()
        return False

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.closed:
            raise StopAsyncIteration
        self.started.set()
        item = await self.queue.get()
        if isinstance(item, Exception):
            raise item
        if item is None:
            self.closed = True
            raise StopAsyncIteration
        return item


async def collect(channel):
    async with channel:
        return [value async for value in channel]


async def main():
    finite = AsyncChannel()
    for value in (8, 13, None, 99):
        finite.queue.put_nowait(value)
    data = await collect(finite)
    last = await asyncio.wait_for(anext(finite, "koniec"), timeout=1)
    if data != [8, 13] or last != "koniec" or not finite.released.is_set():
        raise AssertionError("Kanał powinien zakończyć odczyt")

    broken = AsyncChannel()
    broken.queue.put_nowait(ValueError("Uszkodzony odczyt"))
    try:
        await collect(broken)
    except ValueError:
        if not broken.closed or not broken.released.is_set():
            raise AssertionError("Nie zwolniono zasobu po błędzie")
    else:
        raise AssertionError("Błąd odczytu został stłumiony")

    pending = AsyncChannel()
    task = asyncio.create_task(collect(pending))
    await pending.started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        if not pending.closed or not pending.released.is_set():
            raise AssertionError("Nie zwolniono zasobu po anulowaniu")
        print("Anulowanie dotarło do klienta, kanał zamknięty")
    else:
        raise AssertionError("Anulowanie zostało stłumione")


asyncio.run(main())
