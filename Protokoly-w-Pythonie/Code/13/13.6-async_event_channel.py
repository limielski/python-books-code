import asyncio

class EventChannel:
    async def __aenter__(self):
        print("Start kanału")
        return self

    async def __aexit__(self, exc_type, exc, tb):
        print("Koniec kanału")
        return False

    async def events(self):
        for message in ("Stanowisko A nadaje", "Stanowisko B nadaje", "Odczyt zakończony"):
            await asyncio.sleep(0.01)
            yield message

async def main():
    async with EventChannel() as channel:
        async for message in channel.events():
            print(message)

asyncio.run(main())
