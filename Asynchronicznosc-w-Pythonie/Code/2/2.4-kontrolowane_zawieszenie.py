import asyncio
import inspect


async def read_sensor(ready, started, trace):
    trace.append("start")
    started.set()
    await ready.wait()
    trace.append("odczyt")
    return 17


async def ready_on_entry():
    ready, started = asyncio.Event(), asyncio.Event()
    ready.set()
    trace = []
    assert inspect.iscoroutinefunction(read_sensor)
    operation = read_sensor(ready, started, trace)
    assert inspect.iscoroutine(operation)
    assert inspect.isawaitable(operation)
    assert trace == []
    value = await operation
    assert trace == ["start", "odczyt"]
    return value


async def controlled_suspension():
    ready, started = asyncio.Event(), asyncio.Event()
    trace = []
    async with asyncio.TaskGroup() as group:
        task = group.create_task(read_sensor(ready, started, trace))
        await started.wait()
        assert trace == ["start"]
        assert not task.done()
        ready.set()
    assert trace == ["start", "odczyt"]
    value = await task
    assert value == task.result()
    return value


if __name__ == "__main__":
    print(asyncio.run(ready_on_entry()))
    print(asyncio.run(controlled_suspension()))
