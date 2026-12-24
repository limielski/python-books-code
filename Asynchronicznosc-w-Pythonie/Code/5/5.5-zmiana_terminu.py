import asyncio


async def trial(already_ready):
    ready = asyncio.Event()
    if already_ready:
        ready.set()
    loop = asyncio.get_running_loop()
    budget = asyncio.timeout(None)
    try:
        async with budget:
            assert budget.when() is None
            budget.reschedule(loop.time())
            await ready.wait()
    except TimeoutError:
        return "limit", budget.expired()
    else:
        return "odczyt", budget.expired()


async def main():
    waiting = await trial(False)
    available = await trial(True)
    assert waiting == ("limit", True)
    assert available == ("odczyt", False)


if __name__ == "__main__":
    asyncio.run(main())
