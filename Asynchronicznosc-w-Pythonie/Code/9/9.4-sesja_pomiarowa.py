import asyncio
from collections.abc import Awaitable, Callable, Iterable
from contextlib import asynccontextmanager
from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    value: int


@dataclass(frozen=True)
class Missing:
    pass


def validated_plan(names: Iterable[str], unavailable: Iterable[str]):
    names = tuple(names)
    unavailable = tuple(unavailable)
    if any(not isinstance(name, str) or not name.strip()
           for name in (*names, *unavailable)):
        raise ValueError("każda nazwa musi być niepustym napisem")
    if len(set(names)) != len(names):
        raise ValueError("powtórzona nazwa")
    missing = set(unavailable)
    if not missing <= set(names):
        raise ValueError("brakujące stanowisko spoza planu")
    return names, missing


@asynccontextmanager
async def connection(trace: list[str]):
    trace.append("otwarcie")
    try:
        yield
    finally:
        trace.append("zamknięcie")


async def collect(
    names: Iterable[str],
    unavailable: Iterable[str],
    read: Callable[[str], Awaitable[int]],
    trace: list[str],
) -> dict[str, Reading | Missing]:
    plan, missing = validated_plan(names, unavailable)
    if not plan:
        return {}

    async def read_one(name):
        trace.append(f"{name}: start")
        try:
            if name in missing:
                # Model braku gotowości. Produkcyjny klient ustala realny limit.
                async with asyncio.timeout(0):
                    await asyncio.Event().wait()
            return Reading(await read(name))
        except TimeoutError:
            if name not in missing:
                raise
            return Missing()
        finally:
            trace.append(f"{name}: koniec")

    async with connection(trace):
        async with asyncio.TaskGroup() as group:
            tasks = {
                name: group.create_task(read_one(name), name=f"pomiar:{name}")
                for name in plan
            }
        return {name: task.result() for name, task in tasks.items()}


async def main():
    async def fixture(name):
        return {"A": 0, "B": 12}[name]

    trace = []
    reports = await collect(["A", "B"], ["B"], fixture, trace)
    print(reports)
    assert trace[0] == "otwarcie" and trace[-1] == "zamknięcie"


if __name__ == "__main__":
    asyncio.run(main())
