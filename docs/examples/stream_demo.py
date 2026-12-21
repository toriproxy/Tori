"""Send synthetic WebSocket, gRPC and SSE traffic through a local Tori proxy."""

import argparse
import asyncio
import gzip

from aiohttp import ClientSession, web

GREETING = b"\x0a\x05Hello"


def frame(message: bytes, *, compressed: bool = False) -> bytes:
    body = gzip.compress(message, mtime=0) if compressed else message
    return bytes([compressed]) + len(body).to_bytes(4, "big") + body


async def run(port: int, count: int, interval: float) -> None:
    proxy = f"http://127.0.0.1:{port}"

    async def events(req: web.Request) -> web.StreamResponse:
        result = web.StreamResponse(headers={"Content-Type": "text/event-stream"})
        await result.prepare(req)
        for n in range(1, count + 1):
            await result.write(
                f"id: {n}\nevent: update\ndata: North gate\ndata: {n} visitors\n\n".encode()
            )
            await asyncio.sleep(interval)
        return result

    async def echo(req: web.Request) -> web.WebSocketResponse:
        socket = web.WebSocketResponse()
        await socket.prepare(req)
        await socket.send_str(await socket.receive_str())
        await socket.send_bytes(await socket.receive_bytes())
        await socket.close(message=b"Demo complete")
        return socket

    async def messages(req: web.Request) -> web.Response:
        if await req.read() != frame(GREETING):
            raise web.HTTPBadRequest()
        return web.Response(
            body=frame(GREETING, compressed=True) + frame(b"\x0a\x05World"),
            content_type="application/grpc+proto",
            headers={"grpc-encoding": "gzip"},
        )

    app = web.Application()
    app.router.add_get("/events", events)
    app.router.add_get("/socket", echo)
    app.router.add_post("/demo.Greeter/Watch", messages)
    runner = web.AppRunner(app)
    await runner.setup()
    try:
        await web.TCPSite(runner, "127.0.0.1", 0).start()
        base = f"http://127.0.0.1:{runner.addresses[0][1]}"
        async with ClientSession(trust_env=False) as client:
            async with client.ws_connect(base + "/socket", proxy=proxy) as socket:
                await socket.send_str("North gate")
                assert await socket.receive_str() == "North gate"
                await socket.send_bytes(GREETING)
                assert await socket.receive_bytes() == GREETING
            print("WebSocket echo passed. Select /socket for four messages.", flush=True)
            async with client.post(
                base + "/demo.Greeter/Watch",
                data=frame(GREETING),
                headers={"Content-Type": "application/grpc"},
                proxy=proxy,
            ) as result:
                assert await result.read() == frame(GREETING, compressed=True) + frame(
                    b"\x0a\x05World"
                )
            print(
                "gRPC envelopes passed. Select /demo.Greeter/Watch for Hello and World.", flush=True
            )
            async with client.get(base + "/events", proxy=proxy) as result:
                result.raise_for_status()
                print(f"Streaming {count} updates. Select /events and try Follow.", flush=True)
                assert (await result.read()).count(b"event: update") == count
            print("SSE delivery passed.")
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8888)
    parser.add_argument(
        "--burst", action="store_true", help="Send 300 updates quickly to exercise retention"
    )
    args = parser.parse_args()
    asyncio.run(run(args.port, 300 if args.burst else 45, 0.01 if args.burst else 1.0))
