# Network Chats

A minimal peer-to-peer chat program. Two machines connect **directly** over a WebSocket and exchange messages in real time — no central server, no relay. One side listens, the other dials in; once connected, both sides are equal and can send and receive freely.

## How it works

A WebSocket connection is full-duplex — once open, both ends can send *and* receive over the same connection. So there is no "server" in the chat sense: the only asymmetry is at startup, where one process has to listen and the other has to connect (TCP requires this). After the handshake, both run the identical send/receive loop.

- **Listen mode** opens a port and waits for a peer.
- **Connect mode** dials a peer's IP and port.

Messages travel directly between the two machines.

> **Note:** This works when both machines can reach each other's IP address — i.e. they're on the **same network/WiFi**. Across two different home networks it won't connect directly, because of NAT (which is the reason apps like WhatsApp route through servers).

## Requirements

- Python 3.9+
- The `websockets` library

## Setup

Clone the repo and set up a virtual environment on **each** machine that will chat:

```bash
git clone https://github.com/YOURNAME/network-chats.git
cd network-chats

python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

pip install websockets
```

## Running it

You need two processes. They can be on the same machine (for testing) or on two different machines on the same network.

### Test on one machine

Open two terminals (activate the venv in each).

Terminal 1 — start the listener:

```bash
python3 chat.py --listen 8000
```

Terminal 2 — connect to it:

```bash
python3 chat.py --connect 127.0.0.1:8000
```

Type a message in either terminal and press Enter — it appears in the other, prefixed with `peer:`.

### Chat across two machines

Both machines must be on the **same WiFi/network**.

1. On the **listener** machine, find its local IP address:

```bash
   # Linux
   hostname -I

   # macOS
   ipconfig getifaddr en0
```

   Use the address that looks like `192.168.x.x`.

2. On the **listener** machine, start listening:

```bash
   python3 chat.py --listen 8000
```

3. On the **other** machine, connect using the listener's IP:

```bash
   python3 chat.py --connect 192.168.0.25:8000
```

   (replace `192.168.0.25` with the IP from step 1)

Now type back and forth.

## Usage
python3 chat.py --listen PORT        # wait for a peer on PORT
python3 chat.py --connect IP:PORT    # dial a peer at IP:PORT

Exactly one of `--listen` or `--connect` is required.

## Troubleshooting

- **Connection refused / hangs when connecting:** make sure the listener is running *first*, and that you used the correct IP.
- **Works on one machine but not across two:** the listener machine's firewall is likely blocking the port. Allow incoming connections on port `8000`. Also double-check both machines are on the same WiFi.
- **`externally-managed-environment` error on install:** you're installing outside a virtual environment. Activate the venv first (`source venv/bin/activate`).

## Stopping

Press `Ctrl+C` in either terminal to quit.