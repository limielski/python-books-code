import asyncio
import time

async def trial(blocking):
    trace = []
    async def first():
        trace.append("A start")
        if blocking:
            time.sleep(.01)
        else:
            await asyncio.sleep(0)
        trace.append("A end")
    async def second():
        trace.append("B")
    await asyncio.gather(first(), second())
    print(trace)

asyncio.run(trial(True))
asyncio.run(trial(False))
