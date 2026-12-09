import asyncio

async def main():
    count = 0
    lock = asyncio.Lock()
    async def add():
        nonlocal count
        async with lock:
            old = count
            await asyncio.sleep(0)
            count = old + 1
    await asyncio.gather(add(), add())
    print(count)

asyncio.run(main())
