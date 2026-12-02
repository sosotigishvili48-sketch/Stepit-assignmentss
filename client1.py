
import asyncio
import websockets

async def receive_messages(websocket):
    try:
        async for message in websocket:
            print(message)
    except websockets.ConnectionClosed:
        print("Disconnected from server")


async def main():
    username = input("Enter your username: ")

    async with websockets.connect(
        "ws://localhost:8765"
    ) as websocket:

        await websocket.send(username)

        receive_task = asyncio.create_task(
            receive_messages(websocket)
        )

        try:
            while True:
                message = await asyncio.to_thread(input, "")

                if message == "/exit":
                    break

                await websocket.send(message)

        finally:
            receive_task.cancel()


asyncio.run(main())
