import asyncio


async def observe(deferred):
    loop = asyncio.get_running_loop()
    trace = []
    result = loop.create_future()
    if deferred:
        loop.call_soon(result.set_result, 17)
    else:
        result.set_result(17)
    loop.call_soon(trace.append, "obserwator")
    value = await result
    before = tuple(trace)
    await asyncio.sleep(0)
    return value, before, tuple(trace)


async def main():
    ready = await observe(False)
    later = await observe(True)
    assert ready == (17, (), ("obserwator",))
    assert later == (17, ("obserwator",), ("obserwator",))


if __name__ == "__main__":
    asyncio.run(main())
