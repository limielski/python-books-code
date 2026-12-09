import asyncio
import sys

async def older(queue):
    while True:
        try:
            item = await queue.get()
        except asyncio.QueueShutDown:
            return
        yield item

async def main():
    queue = asyncio.Queue()
    await queue.put("A")
    queue.shutdown()
    if sys.version_info >= (3, 16):
        source = aiter(queue.get, stop_exception=asyncio.QueueShutDown)
    else:
        source = older(queue)
    async for item in source:
        print(item)
        queue.task_done()
    await queue.join()

asyncio.run(main())


async def until_value():
    values = iter([1, 2, None])
    async def receive():
        return next(values)
    async def compatible():
        while True:
            value = await receive()
            if value is None:
                return
            yield value
    if sys.version_info >= (3, 16):
        source = aiter(receive, stop_value=None)
    else:
        source = compatible()
    async for value in source:
        print(value)

asyncio.run(until_value())
