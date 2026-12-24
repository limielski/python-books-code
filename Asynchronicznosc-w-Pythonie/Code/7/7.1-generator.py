import asyncio

async def stream():
    for n in (1, -2, 0, 3):
        await asyncio.sleep(0)
        print("utworzono", n)
        yield n

async def main():
    async for n in stream():
        print("odebrano", n)

asyncio.run(main())
