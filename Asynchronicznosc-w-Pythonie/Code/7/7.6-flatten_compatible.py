import asyncio

async def chunks():
    for batch in ([1, 2], [], [3]):
        await asyncio.sleep(0)
        yield batch

async def main():
    source = (x async for batch in chunks() for x in batch)
    async for x in source:
        print(x)

asyncio.run(main())
