import asyncio
import sys
async def main():
    values = iter([1, 2])
    async def read():
        try:
            return next(values)
        except StopIteration:
            raise EOFError from None
    async def portable():
        while True:
            try:
                value = await read()
            except EOFError:
                return
            yield value
    stream = (aiter(read, stop_exception=EOFError)
              if sys.version_info >= (3, 16) else portable())
    result = [x async for x in stream]
    if result != [1, 2]:
        raise AssertionError("Niepoprawna sekwencja")
asyncio.run(main())
print("OK")
