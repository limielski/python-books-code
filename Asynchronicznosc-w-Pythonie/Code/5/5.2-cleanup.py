import asyncio

async def main():
    try:
        async with asyncio.timeout(0):
            try:
                print("start")
                await asyncio.Event().wait()
            finally:
                print("sprzatanie")
    except TimeoutError:
        print("limit")

asyncio.run(main())
