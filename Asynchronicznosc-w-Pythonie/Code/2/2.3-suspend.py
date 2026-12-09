import asyncio

async def read():
    number = 7
    print("przed", number)
    await asyncio.sleep(0)
    return number * 2

async def main():
    print("start")
    result = await read()
    print("wynik", result)

asyncio.run(main())
