import asyncio


async def read_all(names):
    names = tuple(names)
    ready = [asyncio.Event() for _ in names]
    release = [asyncio.Event() for _ in names]
    trace = []

    async def read(index, name):
        ready[index].set()
        await release[index].wait()
        trace.append(index)
        return name

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(read(i, name)) for i, name in enumerate(names)]
        for signal in ready:
            await signal.wait()
        for index in reversed(range(len(names))):
            release[index].set()
            await tasks[index]
        results = await asyncio.gather(*tasks)
    return results, trace


async def count_two(protected):
    count = 0
    lock, barrier = asyncio.Lock(), asyncio.Barrier(2)

    async def increment():
        nonlocal count
        if protected:
            async with lock:
                before = count
                await asyncio.sleep(0)  # Wymuszamy próbę przeplotu.
                count = before + 1
        else:
            before = count
            await barrier.wait()
            count = before + 1

    async with asyncio.TaskGroup() as group:
        group.create_task(increment())
        group.create_task(increment())
    return count


async def main():
    print(await read_all(["A", "B"]))
    print(await count_two(False), await count_two(True))


if __name__ == "__main__":
    asyncio.run(main())
