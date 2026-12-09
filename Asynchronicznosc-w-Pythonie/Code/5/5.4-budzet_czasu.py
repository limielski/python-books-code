import asyncio
from dataclasses import dataclass
from enum import Enum, auto


class Status(Enum):
    READY = auto()
    DEADLINE = auto()


@dataclass(frozen=True)
class Report:
    status: Status
    value: int | None


async def read_at(receive, deadline):
    budget = asyncio.timeout_at(deadline)
    try:
        async with budget:
            value = await receive()
    except TimeoutError:
        if not budget.expired():
            raise
        return Report(Status.DEADLINE, None)
    return Report(Status.READY, value)


async def read_pair(first, second, seconds):
    deadline = asyncio.get_running_loop().time() + seconds
    return await read_at(first, deadline), await read_at(second, deadline)


async def demo():
    available, pending = asyncio.Event(), asyncio.Event()
    available.set()

    async def receive(gate, value):
        await gate.wait()
        return value

    reports = await read_pair(
        lambda: receive(available, 0), lambda: receive(pending, 9), 0
    )
    print(*reports, sep="\n")


if __name__ == "__main__":
    asyncio.run(demo())
