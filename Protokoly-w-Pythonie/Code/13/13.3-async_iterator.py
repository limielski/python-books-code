import asyncio

class EventStream:
    def __init__(self, events):
        self._events = iter(events)

    def __aiter__(self):
        return self

    async def __anext__(self):
        try:
            event = next(self._events)
        except StopIteration:
            raise StopAsyncIteration from None
        await asyncio.sleep(0.01)
        return event

async def main():
    async for event in EventStream(["start", "sample", "stop"]):
        print(event)

asyncio.run(main())
