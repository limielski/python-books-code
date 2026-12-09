import asyncio

async def main():
    loop = asyncio.get_running_loop()
    print("dziala:", loop.is_running())
    return 42

if __name__ == "__main__":
    print(asyncio.run(main()))
