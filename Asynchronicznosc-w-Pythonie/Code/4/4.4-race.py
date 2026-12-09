import asyncio

async def main():
    count = 0
    readers = 0
    gate = asyncio.Event()
    async def add():
        nonlocal count, readers
        old = count
        readers += 1
        if readers == 2:
            gate.set()
        await gate.wait()
        count = old + 1
    await asyncio.gather(add(), add())
    print(count)

asyncio.run(main())
