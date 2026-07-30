import argparse
import asyncio
import websockets

parser = argparse.ArgumentParser()
group = parser.add_mutually_exclusive_group(required=True)
group.add_argument("--listen", type=int)
group.add_argument("--connect", type=str)
args = parser.parse_args()

async def chat(ws):
    async def send():
        while True:
            msg = await asyncio.to_thread(input, "")
            await ws.send(msg)

    async def receive():
        async for msg in ws:
            print("peer:", msg)

    await asyncio.gather(send(), receive())

async def handler(ws):
    print("peer connected")
    await chat(ws)

async def run_listen(port):
    async with websockets.serve(handler, "0.0.0.0", port):
        print(f"listening on port {port}")
        await asyncio.Future()

async def run_connect(target):
    ip, port = target.split(":")
    async with websockets.connect(f"ws://{ip}:{port}") as ws:
        print("connected")
        await chat(ws)

if args.listen:
    asyncio.run(run_listen(args.listen))
else:
    asyncio.run(run_connect(args.connect))