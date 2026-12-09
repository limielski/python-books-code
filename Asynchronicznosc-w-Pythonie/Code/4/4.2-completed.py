import asyncio

async def main():
    task = asyncio.create_task(asyncio.sleep(0, result=7))
    async for done in asyncio.as_completed([task]):
        print(done is task, await done)

asyncio.run(main())
