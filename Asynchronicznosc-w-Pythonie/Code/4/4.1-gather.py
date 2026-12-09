import asyncio

async def read(name):
    await asyncio.sleep(0)
    return name

async def main():
    a = asyncio.create_task(read("A"))
    b = asyncio.create_task(read("B"))
    print(await asyncio.gather(a, b))

asyncio.run(main())
