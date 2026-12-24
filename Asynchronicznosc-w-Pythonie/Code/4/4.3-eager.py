import asyncio
import sys


async def observe(eager):
    trace = []

    async def work():
        trace.append("start")
        return 7

    if sys.version_info >= (3, 14):
        task = asyncio.create_task(work(), eager_start=eager)
    else:
        loop = asyncio.get_running_loop()
        previous = loop.get_task_factory()
        try:
            factory = asyncio.eager_task_factory if eager else None
            loop.set_task_factory(factory)
            task = asyncio.create_task(work())
        finally:
            loop.set_task_factory(previous)

    before = tuple(trace)
    value = await task
    return before, value


async def main():
    for eager in (False, True):
        before, value = await observe(eager)
        print(eager, before, value)


if __name__ == "__main__":
    asyncio.run(main())
