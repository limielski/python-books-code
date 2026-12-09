import asyncio
import sys

async def value():
    return 42

class Ready:
    def __await__(self):
        return value().__await__()

async def wrapper():
    return await Ready()

if sys.version_info >= (3, 14):
    print(asyncio.run(Ready()))
else:
    print(asyncio.run(wrapper()))
