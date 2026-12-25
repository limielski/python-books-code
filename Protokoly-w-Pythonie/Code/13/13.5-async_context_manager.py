import asyncio

class Connection:
    async def __aenter__(self):
        await asyncio.sleep(0.01)
        print("Połączenie otwarte")
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await asyncio.sleep(0.01)
        print("Połączenie zamknięte")
        return False

    async def send(self, message):
        await asyncio.sleep(0.01)
        print("Wysłano:", message)

async def main():
    async with Connection() as connection:
        await connection.send("Pomiar zakończony")

asyncio.run(main())
