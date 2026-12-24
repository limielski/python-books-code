import asyncio


async def request(port, *, expire=False):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    try:
        async with asyncio.timeout(0 if expire else None):
            return (await reader.readuntil(b"\n")).removesuffix(b"\n")
    finally:
        writer.close()
        await writer.wait_closed()


async def controlled_read(payload, *, expire=False):
    connected = asyncio.Event()
    release = asyncio.Event()

    async def serve(reader, writer):
        try:
            connected.set()
            await release.wait()
            if not expire:
                writer.write(payload)
                await writer.drain()
        finally:
            writer.close()
            await writer.wait_closed()

    async with asyncio.TaskGroup() as group:
        server = await asyncio.start_server(
            lambda reader, writer: group.create_task(serve(reader, writer)),
            "127.0.0.1",
            0,
        )
        async with server:
            port = server.sockets[0].getsockname()[1]

            async def client():
                try:
                    return await request(port, expire=expire)
                except (asyncio.IncompleteReadError, TimeoutError) as error:
                    return error
                finally:
                    release.set()

            pending = group.create_task(client())
            await connected.wait()
            if not expire:
                release.set()
    return pending.result()


async def main():
    complete = await controlled_read(b"17\n")
    partial = await controlled_read(b"17")
    expired = await controlled_read(b"17\n", expire=True)

    if complete != b"17":
        raise AssertionError("niepoprawny pełny wiersz")
    if not isinstance(partial, asyncio.IncompleteReadError):
        raise AssertionError("oczekiwano końca danych przed LF")
    if partial.partial != b"17":
        raise AssertionError("utracono część wiersza")
    if not isinstance(expired, TimeoutError):
        raise AssertionError("oczekiwano przekroczenia limitu")
    print("pełny wiersz, częściowy odczyt przed EOF i brak gotowości")


if __name__ == "__main__":
    asyncio.run(main())
