import asyncio
from contextvars import ContextVar

reference = ContextVar("reference", default="brak")

async def read():
    return reference.get()

async def main():
    first = reference.set("A")
    try:
        async with asyncio.TaskGroup() as group:
            task_a = group.create_task(read())
            second = reference.set("B")
            try:
                task_b = group.create_task(read())
            finally:
                reference.reset(second)
        values = [task_a.result(), task_b.result()]
        assert values == ["A", "B"]
    finally:
        reference.reset(first)

asyncio.run(main())
