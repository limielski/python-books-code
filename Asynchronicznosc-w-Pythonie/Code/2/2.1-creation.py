import asyncio

def normal():
    print("zwykla")

async def read():
    print("korutyna")
    return 7

normal()
coro = read()
print("utworzono obiekt")
print(asyncio.run(coro))
