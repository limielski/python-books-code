import asyncio

class CalibrationResult:
    def __init__(self, result):
        self.result = result

    def __await__(self):
        async def compute():
            await asyncio.sleep(0.01)
            return self.result
        return compute().__await__()

async def main():
    result = await CalibrationResult("Zdobyto próbka")
    print(result)

asyncio.run(main())
