import asyncio

async def trial(ready):
    gate = asyncio.Event()
    if ready:
        gate.set()
    try:
        async with asyncio.timeout(0):
            await gate.wait()
        print("raport")
    except TimeoutError:
        print("brak raportu")

asyncio.run(trial(True))
asyncio.run(trial(False))
