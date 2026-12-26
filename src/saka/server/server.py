import asyncio, json
from websockets.asyncio.server import serve, ServerConnection, broadcast

clients: set[ServerConnection] = set()
loop: asyncio.AbstractEventLoop | None = None


async def on_connect(conn: ServerConnection):
    clients.add(conn)
    try:
        async for payload in conn:
            await conn.send(f"Reply: {payload}")
    finally:
        clients.discard(conn)


async def run_websocket():
    global loop
    print("Running websocket")
    loop = asyncio.get_running_loop()
    async with serve(on_connect, "127.0.0.1", 5414):
        await asyncio.Future()


def broadcast_listening():
    broadcast_data = {"type": "listening", "content": "I'm listening"}
    broadcast_raw(broadcast_data)


def broadcast_message(message: str):
    broadcast_data = {"type": "response", "content": message}
    broadcast_raw(broadcast_data)


def broadcast_prompt(prompt: str):
    broadcast_data = {"type": "prompt", "content": prompt}
    broadcast_raw(broadcast_data)


def broadcast_command(command: str, params: dict):
    broadcast_data = {"type": "command", "command": command, "params": params}
    broadcast_raw(broadcast_data)


def broadcast_raw(raw: object):
    if loop is None:
        return
    loop.call_soon_threadsafe(broadcast, clients, json.dumps(raw))


def start_websocket_server():
    asyncio.run(run_websocket())
