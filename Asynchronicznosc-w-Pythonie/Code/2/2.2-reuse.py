import asyncio

async def read():
    return 7

async def main():
    first = read()
    print(await first, await read())
    try:
        await first
    except RuntimeError:
        print("korutyna zakonczona")

asyncio.run(main())
