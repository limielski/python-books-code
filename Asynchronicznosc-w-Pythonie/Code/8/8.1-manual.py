import asyncio

async def open_link():
    await asyncio.sleep(0)
    print("otwarto")
    return "uchwyt"

async def close_link():
    await asyncio.sleep(0)
    print("zamknieto")

async def main():
    link = await open_link()
    try:
        print(link)
    finally:
        await close_link()

asyncio.run(main())
