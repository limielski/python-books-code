import asyncio

async def incoming_events():
    for event in ("start", "sample", "stop"):
        await asyncio.sleep(0.01)
        yield event

async def main():
    async for event in incoming_events():
        print(event)

asyncio.run(main())
