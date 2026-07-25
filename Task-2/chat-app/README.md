# LAN Chat Application (TCP)

A real-time, terminal-based LAN chat application built entirely with Python's
standard library (`socket` and `threading` modules). No external libraries,
no HTTP, no WebSockets — just raw TCP sockets.

---

## Project Description

This project implements a **client-server chat system** that works over a
Local Area Network (LAN). A single server process runs on one machine and
multiple clients connect to it from other machines on the same network.

- The **server** listens on port **9000**, accepts multiple clients, and
  broadcasts every message it receives from one client to **all other**
  connected clients.
- Each **client** connects to the server, picks a display name (username),
  and can simultaneously send and receive messages thanks to threading.

---

## Requirements

- **Python 3.6+** (uses `socket`, `threading`, and `input()` — all standard)
- No external packages or libraries
- All machines must be on the **same local network** (LAN)
- Port **9000** must be **open** (not blocked by a firewall)

---

## How to Run the Server

1. Open a terminal / command prompt on the machine that will act as the server.
2. Navigate to the `chat-app/` directory.
3. Run:
   ```bash
   python server.py
   ```
4. You should see:
   ```
   [*] Server listening on 0.0.0.0:9000
   ```
5. The server runs until you press **Ctrl+C** to shut it down.

> **Note:** The server does not send messages itself — it only relays them
> between clients. You can also run a client on the same machine to chat.

---

## How to Run Clients

1. Open a terminal on any machine on the same LAN (including the server machine).
2. Navigate to the `chat-app/` directory.
3. Run:
   ```bash
   python client.py
   ```
4. When prompted, enter the **server's IP address**.
5. Enter your desired **username**.
6. Start typing messages! Each message is broadcast to all other connected
   clients (but not back to yourself).

---

## How to Find the Server IP on Windows

1. Open **Command Prompt** (`Win + R`, type `cmd`, press Enter).
2. Type:
   ```bash
   ipconfig
   ```
3. Look for the network adapter you are using:
   - **Wi-Fi** → look for "Wireless LAN adapter Wi-Fi"
   - **Ethernet** → look for "Ethernet adapter Ethernet"
4. Find the line that says **IPv4 Address** (e.g., `192.168.1.10`).
5. That is the IP address you should enter when clients ask for the server IP.

**On Linux / macOS:**
```bash
ip addr show   # or: ifconfig
```
Look for `inet` under your active interface (e.g., `wlan0` or `eth0`).

---

## How to Connect Clients on the Same LAN

1. **Server machine** — ensure `server.py` is running (see above).
2. **Client machine A** — run `python client.py`, enter the server's IP,
   choose a username, and start chatting.
3. **Client machine B** — repeat the same steps (same server IP).
4. All messages typed on any client will appear on all **other** clients.

> **Tip:** Test locally first by running both server and client on the same
> machine using IP `127.0.0.1` (localhost).

---

## Explanation of Key Socket Concepts

### `socket.AF_INET`

- **AF** stands for **Address Family**.
- `AF_INET` specifies **IPv4** addressing (e.g., `192.168.1.10`).
- This is the most common address family for LAN / Internet communication.
- Alternative: `AF_INET6` for IPv6.

### `socket.SOCK_STREAM`

- **SOCK_STREAM** means a **TCP** (Transmission Control Protocol) socket.
- TCP is **reliable** — data arrives in order, with retransmission if packets
  are lost.
- It is **connection-oriented** — a connection must be established before data
  can flow.
- Alternative: `SOCK_DGRAM` for UDP (unreliable, connectionless).

### `bind()`

- `server_socket.bind((host, port))` **assigns** the socket to a specific
  IP address and port number on the local machine.
- The server must call `bind()` so that the operating system knows which
  port to deliver incoming TCP segments to.
- `"0.0.0.0"` means "listen on **all** network interfaces".

### `listen()`

- `server_socket.listen(backlog)` tells the OS to start accepting incoming
  connection requests.
- The `backlog` argument (e.g., 5) is the maximum number of pending
  connections that can be queued before new ones are rejected.
- After `listen()`, the socket is ready to accept clients.

### `accept()`

- `client_socket, client_address = server_socket.accept()` **blocks** until
  a client connects.
- It returns a **new socket** object (`client_socket`) that communicates
  exclusively with that one client, and the client's address tuple.
- The original `server_socket` keeps listening for new connections.

### `recv()`

- `socket.recv(buffer_size)` **receives data** from the socket.
- It blocks until data arrives or the connection is closed.
- Returns a **bytes** object. An empty `b""` means the remote side closed
  the connection.
- `buffer_size` (e.g., 1024) is the maximum number of bytes to read at once.

### `send()`

- `socket.send(data)` sends data **once** (may not send all bytes).
- **`sendall(data)`** is preferred — it loops internally until **all** data
  has been sent or an error occurs.
- Data must be **bytes**; strings must be encoded first (e.g., `.encode("utf-8")`).

### `close()`

- `socket.close()` **terminates** the connection and frees OS resources.
- After closing, the socket can no longer be used for sending or receiving.
- Always call `close()` in a `finally` block to ensure cleanup even if an
  error occurs.

---

## How Message Broadcasting Works

The server maintains a **list** (`connected_clients`) of every connected
client, each represented as a dictionary with a `socket` and an `address`.

When the server receives a message from **Client A**:

1. The `handle_client()` thread for Client A calls `broadcast_message()`.
2. `broadcast_message()` **locks** the client list (with `clients_lock`) to
   prevent race conditions if another thread is modifying the list at the
   same time.
3. It **iterates** over a copy of `connected_clients`.
4. For each client in the list:
   - If the client is **the original sender** (Client A), **skip** it so the
     sender does not see their own message echoed back.
   - Otherwise, call `sendall()` to **forward** the raw bytes to that client.
5. If sending to a client fails, that client's socket is **closed** and the
   client is **removed** from the list.

This design ensures that:
- Every message reaches all participants **except** the original sender.
- The server stays responsive because each client has its own thread.
- Disconnected clients are cleaned up promptly.

---

## Project Structure

```
chat-app/
├── server.py       # TCP server (broadcaster)
├── client.py       # TCP client (sender + receiver)
├── README.md       # This file
└── .gitignore      # Git ignore rules
```

