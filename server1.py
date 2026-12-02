
import asyncio
import websockets

clients = {}

async def broadcast(message):
    for client in list(clients):
        try:
            await client.send(message)
        except:
            pass

async def handler(websocket):
    username = await websocket.recv()
    clients[websocket] = username

    print(f"{username} joined the chat")
    await broadcast(f"{username} joined the chat")

    try:
        async for message in websocket:

            if message == "/users":
                users = ", ".join(clients.values())
                await websocket.send(f"Online users: {users}")

            elif message.startswith("/echo "):
                text = message[6:]
                await websocket.send(
                    f"[You]: {text.upper()}"
                )

            else:
                await broadcast(f"{username}: {message}")

    finally:
        clients.pop(websocket, None)
        print(f"{username} left the chat")
        await broadcast(f"{username} left the chat")


async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Chat server started!")
        await asyncio.Future()


asyncio.run(main())
