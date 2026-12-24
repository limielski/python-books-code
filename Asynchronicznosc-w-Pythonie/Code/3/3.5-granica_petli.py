import asyncio
from contextvars import ContextVar
from threading import get_ident


station = ContextVar("station", default="A")


async def collect():
    loop = asyncio.get_running_loop()
    result = loop.create_future()
    loop.call_soon(result.set_result, 17)
    return f"{station.get()}: {await result}"


def run_once():
    return asyncio.run(collect())


async def inside_running_loop():
    coroutine = collect()
    try:
        # Kontrolowana demonstracja błędnego punktu wejścia.
        asyncio.run(coroutine)
    except RuntimeError:
        coroutine.close()
    else:
        raise AssertionError("drugie run w tym samym wątku")
    return await collect()


async def move_blocking_call():
    def blocking_library_call():
        return get_ident(), station.get()

    owner = get_ident()
    worker, context_value = await asyncio.to_thread(blocking_library_call)
    assert worker != owner
    return context_value


async def compare_contexts():
    token = station.set("B")
    try:
        worker_value = await move_blocking_call()
    finally:
        station.reset(token)
    return worker_value, station.get()


if __name__ == "__main__":
    print(run_once())
    print(asyncio.run(inside_running_loop()))
    with asyncio.Runner(loop_factory=asyncio.new_event_loop) as runner:
        print(runner.run(collect()))
        print(runner.run(compare_contexts()))
