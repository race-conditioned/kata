# py: implement a simple websocket echo server and client using websockets + asyncio

import asyncio
import websockets


async def echo(websocket):
    async for message in websocket:
        print(f"Server received: {message}")
        await websocket.send(f"Echo: {message}")


async def start_server():
    async with websockets.serve(echo, "localhost", 8765):
        print("WebSocket server running at ws://localhost:8765")
        await asyncio.Future()  # run forever


async def client():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        await websocket.send("Hello WebSocket!")
        reply = await websocket.recv()
        print(f"Client received: {reply}")


async def main():
    # Run server in background
    server_task = asyncio.create_task(start_server())
    await asyncio.sleep(1)  # allow server to start

    # Run client
    await client()

    # Cancel server for cleanup
    server_task.cancel()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Shutting down...")

