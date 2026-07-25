"""
chat-app/server.py
===================
LAN Chat Application — TCP Server

This module implements the server side of a real-time LAN chat application
using Python's standard `socket` and `threading` modules. It follows a
client-server architecture where one server process manages all connected
clients and relays (broadcasts) messages among them.

How it works (high‑level):
  1. The server creates a TCP socket and binds it to a known port (9000).
  2. It listens for incoming client connections.
  3. When a client connects, the server spawns a dedicated thread to handle
     that client (receiving messages).
  4. The main thread keeps listening for new connections.
  5. When a message is received from one client, it is broadcast to every
     *other* connected client.
  6. If a client disconnects (or raises an error), the server removes it
     from the client list and closes its socket safely.
"""

import socket   # Low‑level networking interface (TCP/UDP)
import threading  # Allows handling multiple clients concurrently


# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------
SERVER_HOST = "0.0.0.0"   # Listen on all available network interfaces
SERVER_PORT = 9000         # Port number (must match the client's port)

# List to keep track of every connected client.
# Each entry is a dictionary: {"socket": <socket>, "address": (ip, port)}
connected_clients = []

# A threading.Lock ensures that only one thread modifies `connected_clients`
# at a time, preventing race conditions.
clients_lock = threading.Lock()


# ----------------------------------------------------------------------
# Helper: broadcast a message to all clients except the sender
# ----------------------------------------------------------------------
def broadcast_message(message: bytes, sender_socket: socket.socket) -> None:
    """
    Send `message` to every connected client except `sender_socket`.

    Parameters
    ----------
    message : bytes
        The raw bytes to send (already encoded UTF‑8).
    sender_socket : socket.socket
        The socket of the client that originally sent the message.
        We skip this client so it does not receive its own message back.
    """
    with clients_lock:                 # Safe access to the shared list
        for client in connected_clients[:]:   # Iterate over a *copy* of the list
            client_sock = client["socket"]

            # Do NOT send the message back to the original sender
            if client_sock == sender_socket:
                continue

            try:
                # sendall() keeps trying until all data is transmitted
                client_sock.sendall(message)
            except Exception:
                # If sending fails (e.g. client disconnected unexpectedly),
                # close the socket and remove it from the list.
                print(f"[!] Failed to send to {client['address']}. Removing.")
                client_sock.close()
                connected_clients.remove(client)


# ----------------------------------------------------------------------
# Per‑client handler (runs in a separate thread)
# ----------------------------------------------------------------------
def handle_client(client_socket: socket.socket, client_address: tuple) -> None:
    """
    Continuously receive messages from a single client.

    When a message arrives:
      1. Print it on the server console (for debugging / logging).
      2. Broadcast it to all other connected clients.

    If the client disconnects or an error occurs, the function cleans up:
      - Removes the client from `connected_clients`.
      - Closes its socket.

    Parameters
    ----------
    client_socket : socket.socket
        The socket connected to this specific client.
    client_address : tuple
        The (IP, port) of the client (used for logging).
    """
    print(f"[+] New connection from {client_address}")

    try:
        while True:
            # recv(1024) reads up to 1024 bytes. Blocks until data arrives
            # or the connection is closed (returns empty bytes b"").
            data = client_socket.recv(1024)

            # Empty data means the client has closed the connection gracefully.
            if not data:
                print(f"[-] {client_address} disconnected (empty recv).")
                break

            # Decode the bytes just for server‑side logging
            message_text = data.decode("utf-8").strip()
            print(f"[{client_address}] {message_text}")

            # Forward the raw message to everyone else
            broadcast_message(data, client_socket)

    except ConnectionResetError:
        # Happens when the client crashes or the network drops
        print(f"[-] {client_address} connection reset.")
    except Exception as exc:
        print(f"[!] Error with {client_address}: {exc}")
    finally:
        # Cleanup: remove client from the list and close the socket
        with clients_lock:
            for client in connected_clients[:]:
                if client["socket"] == client_socket:
                    connected_clients.remove(client)
                    break
        client_socket.close()
        print(f"[-] {client_address} fully cleaned up.")


# ----------------------------------------------------------------------
# Server entry point
# ----------------------------------------------------------------------
def start_server() -> None:
    """
    Create a TCP socket, bind to 0.0.0.0:9000, and start accepting clients.

    Each client gets its own thread via `threading.Thread`.
    The main thread loops forever accepting new connections.
    """
    # 1. Create a TCP socket (IPv4)
    #    AF_INET  → Address Family = IPv4
    #    SOCK_STREAM → Reliable, connection‑oriented (TCP)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 2. Allow reuse of the address (so we don't have to wait after a restart)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # 3. Bind the socket to the host and port
    #    bind() assigns a local address to the socket.
    server_socket.bind((SERVER_HOST, SERVER_PORT))

    # 4. Start listening for incoming connections.
    #    The argument (5) is the backlog — the maximum number of queued
    #    connections before the kernel starts dropping new ones.
    server_socket.listen(5)
    print(f"[*] Server listening on {SERVER_HOST}:{SERVER_PORT}")

    try:
        while True:
            # 5. accept() blocks until a client connects.
            #    It returns a NEW socket object for the client and the
            #    client's address tuple (IP, port).
            client_socket, client_address = server_socket.accept()
            print(f"[*] Accepted connection from {client_address}")

            # Store the new client in our shared list
            with clients_lock:
                connected_clients.append({
                    "socket": client_socket,
                    "address": client_address,
                })

            # Start a new thread to handle this client concurrently
            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address),
                daemon=True,   # Thread will automatically exit when main thread exits
            )
            client_thread.start()

    except KeyboardInterrupt:
        # Gracefully shut down when the user presses Ctrl+C
        print("\n[*] Shutting down server...")
    finally:
        # Close the server socket (this stops accept())
        server_socket.close()
        # Close every connected client socket
        with clients_lock:
            for client in connected_clients:
                client["socket"].close()
        print("[*] Server shut down.")


# When this script is run directly (not imported), start the server.
if __name__ == "__main__":
    start_server()

