import asyncio

async def server_reply():
    await asyncio.sleep(0.01)
    return "Zadanie wykonane"

async def main():
    answer = await server_reply()
    print(answer)  # Zadanie wykonane

asyncio.run(main())
