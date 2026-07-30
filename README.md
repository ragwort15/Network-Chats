# Network Chats

A minimal peer-to-peer chat program. Two machines connect **directly** over a WebSocket and exchange messages in real time — no central server, no relay. One side listens, the other dials in; once connected, both sides are equal and can send and receive freely.

> ⚠️ **Works on the same network only.** Both machines must be connected to the **same router / WiFi** (e.g. both on your home WiFi). It will **not** work if the two machines are on different networks — different WiFi, a phone hotspot, or two separate houses — because of NAT. See [How it works](#how-it-works) for why.

## How it works

A WebSocket connection is full-duplex — once open, both ends can send *and* receive over the same connection. So there is no "server" in the chat sense: the only asymmetry is at startup, where one process has to listen and the other has to connect (TCP requires this). After the handshake, both run the identical send/receive loop.

- **Listen mode** opens a port and waits for a peer.
- **Connect mode** dials a peer's IP and port.

Messages travel directly between the two machines.

### Why same network only?

The program connects using a machine's **local IP** (like `192.168.0.25`), which is only meaningful *inside* your own network. A machine on a different network has no way to reach that address — this is the NAT problem, and it's exactly why real chat apps like WhatsApp route messages through servers instead of connecting devices directly. This project keeps things simple and direct, so it stays within one network.

"Same network" means both devices connect through the **same router** — both on the same home WiFi, for example. If their IPs both start with the same first three numbers (e.g. `192.168.0.x`), they're on the same network.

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

## Checking you're on the same network

Before chatting across two machines, confirm they can reach each other.

**1. Find each machine's local IP.** Run the command for its operating system:

```bash
# macOS
ipconfig getifaddr en0

# Linux
hostname -I

# Windows
ipconfig
```

**2. Compare the first three number-groups.** If they match, you're on the same network:

- Machine A `192.168.0.25` and Machine B `192.168.0.31` → both `192.168.0` → **same network** ✓
- Machine A `192.168.0.25` and Machine B `192.168.43.5` → `192.168.0` vs `192.168.43` → **different networks** ✗

**3. (Optional) Prove they can reach each other** by pinging one machine from the other. Using the listener's IP:

```bash
ping 192.168.0.25
```

Replies coming back (`64 bytes from ...`) mean they can see each other. "Request timeout" or no replies means they can't (different network, or a firewall / WiFi client-isolation block). Press `Ctrl+C` to stop.

## Running it

You need two processes. They can be on the same machine (for testing) or on two different machines **on the same network**.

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

Both machines must be on the **same WiFi/network** (see the warning at the top).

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

```bash
python3 chat.py --listen PORT        # wait for a peer on PORT
python3 chat.py --connect IP:PORT    # dial a peer at IP:PORT
```

Exactly one of `--listen` or `--connect` is required.

## Troubleshooting

- **Connection refused / hangs when connecting:** make sure the listener is running *first*, and that you used the correct IP.
- **Nothing connects across two machines:** confirm both are on the **same WiFi/network** — this is the most common cause. Also, the listener machine's firewall may be blocking the port; allow incoming connections on port `8000`.
- **`externally-managed-environment` error on install:** you're installing outside a virtual environment. Activate the venv first (`source venv/bin/activate`).

## Stopping

Press `Ctrl+C` in either terminal to quit.