import asyncio


async def action(name, started, gate):
    started.set()
    await gate.wait()
    return name


async def main():
    gate = asyncio.Event()
    started_a, started_b = asyncio.Event(), asyncio.Event()
    a = asyncio.create_task(action("A", started_a, gate))
    b = asyncio.create_task(action("B", started_b, gate))
    await started_a.wait()
    await started_b.wait()
    print(started_a.is_set(), started_b.is_set())
    print(a.done(), b.done())
    gate.set()
    print(await a, await b)


if __name__ == "__main__":
    asyncio.run(main())
