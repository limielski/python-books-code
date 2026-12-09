import asyncio

async def stream():
    yield 3

async def main():
    it = aiter(stream())
    print(await anext(it))
    print(await anext(it, "koniec"))

asyncio.run(main())
