import asyncio
import sys

async def main():
    trace = []
    async def work():
        trace.append("start")
        return 7
    if sys.version_info >= (3, 14):
        task = asyncio.create_task(work(), eager_start=True)
    else:
        loop = asyncio.get_running_loop()
        previous = loop.get_task_factory()
        try:
            loop.set_task_factory(asyncio.eager_task_factory)
            task = asyncio.create_task(work())
        finally:
            loop.set_task_factory(previous)
    print(trace, await task)

asyncio.run(main())
