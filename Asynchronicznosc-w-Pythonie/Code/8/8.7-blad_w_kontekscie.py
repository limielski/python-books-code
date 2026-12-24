import asyncio
from contextlib import asynccontextmanager

@asynccontextmanager
async def inspect_link(trace):
    try:
        yield "A"
    except ValueError:
        trace.append("niepoprawny odczyt")
        raise
    finally:
        trace.append("zamknięcie")

async def main():
    trace = []
    try:
        async with inspect_link(trace):
            raise ValueError("bez jednostki")
    except ValueError as error:
        assert str(error) == "bez jednostki"
    else:
        raise AssertionError("błąd pozostał w menedżerze")
    assert trace == ["niepoprawny odczyt", "zamknięcie"]

asyncio.run(main())
