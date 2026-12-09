import asyncio

async def action(name, gate):
    await gate.wait()
    return name

async def main():
    gate = asyncio.Event()
    a = asyncio.create_task(action("A", gate))
    b = asyncio.create_task(action("B", gate))
    await asyncio.sleep(0)
    print(a.done(), b.done())
    gate.set()
    print(sorted([await a, await b]))

asyncio.run(main())
