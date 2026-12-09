import asyncio

async def main():
    before = asyncio.all_tasks()
    async with asyncio.TaskGroup() as group:
        task = group.create_task(asyncio.sleep(0, result=42))
    print(task.result())
    print(asyncio.all_tasks() == before)

asyncio.run(main())
