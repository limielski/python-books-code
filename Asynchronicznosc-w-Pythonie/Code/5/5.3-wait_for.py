import asyncio

async def main():
    try:
        await asyncio.wait_for(asyncio.Event().wait(), 0)
    except TimeoutError:
        print("brak raportu")

asyncio.run(main())
