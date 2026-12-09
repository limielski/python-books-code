import asyncio

async def chunks():
    for batch in ([1, 2], [], [3]):
        await asyncio.sleep(0)
        yield batch

async def main():
    source = (*batch async for batch in chunks())
    async for x in source:
        print(x)

asyncio.run(main())
