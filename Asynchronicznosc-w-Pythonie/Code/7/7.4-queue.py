import asyncio

async def main():
    queue = asyncio.Queue()
    await queue.put("A")
    await queue.put("B")
    queue.shutdown()
    while True:
        try:
            value = await queue.get()
        except asyncio.QueueShutDown:
            break
        print(value)
        queue.task_done()
    await queue.join()

asyncio.run(main())
