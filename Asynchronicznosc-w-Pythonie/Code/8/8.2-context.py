import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def link():
    await asyncio.sleep(0)
    print("otwarto")
    try:
        yield "uchwyt"
    finally:
        await asyncio.sleep(0)
        print("zamknieto")

async def main():
    async with link() as handle:
        print(handle)

asyncio.run(main())
