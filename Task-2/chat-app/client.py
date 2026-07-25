"""
chat-app/client.py
==================
LAN Chat Application — TCP Client

This module implements the client side of a real-time LAN chat application.
The client connects to the server via TCP, asks the user for a username,
and then runs two concurrent threads:
  1.  A **sender** thread that reads user input from the terminal and sends
      it to the server.
  2.  A **receiver** thread that continuously listens for incoming messages
      from the server and prints them to the terminal.

Messages are displayed in the format:  [username]: message
"""

import socket   # For TCP networking
import threading  # To send and receive at the same time


# ----------------------------------------------------------------------
# Configuration (must match the server)
# ----------------------------------------------------------------------
SERVER_PORT = 9000


# ----------------------------------------------------------------------
# Receiver thread
# ----------------------------------------------------------------------
def receive_messages(client_socket: socket.socket, username: str) -> None:
    """
    Continuously listen for messages from the server and print them.

    This function is intended to run in a daemon thread. It loops forever:
      1. Calls recv() to get data from the server.
      2. If the data is empty, the server has disconnected — we exit.
      3. Otherwise, decodes and prints the message.

    Parameters
    ----------
    client_socket : socket.socket
        The connected TCP socket.
    username : str
        The local user's name (not strictly needed for receiving, but kept
        for symmetry / future use).
    """
    while True:
        try:
            # recv(1024) reads up to 1024 bytes. This blocks until data arrives
            # or the connection closes (returns b"").
            data = client_socket.recv(1024)

            # Empty bytes means the other side closed the connection
            if not data:
                print("\n[!] Disconnected from server.")
                break

            # Decode from bytes to a string and print (without an extra newline
            # because the message itself may end with a newline).
            message = data.decode("utf-8")
            print(message, end="", flush=True)

        except (ConnectionResetError, ConnectionAbortedError, OSError):
            # If the server crashes or the network drops, we catch the error
            # and stop the thread.
            print("\n[!] Connection lost.")
            break

    # When we exit the loop, close the socket
    client_socket.close()


# ----------------------------------------------------------------------
# Sender loop
# ----------------------------------------------------------------------
def send_messages(client_socket: socket.socket, username: str) -> None:
    """
    Read lines from the terminal and send them to the server.

    Every line is prefixed with `[username]: ` so that the server (and
    ultimately other clients) know who wrote the message.  The string is
    UTF‑8 encoded before being sent over the wire.

    Parameters
    ----------
    client_socket : socket.socket
        The connected TCP socket.
    username : str
        The user's chosen display name.
    """
    try:
        while True:
            # input() blocks until the user types a line and presses Enter
            user_input = input()

            # Format: [username]: user_input
            formatted_message = f"[{username}]: {user_input}\n"

            # Encode the string to bytes and send it
            client_socket.sendall(formatted_message.encode("utf-8"))

    except (EOFError, KeyboardInterrupt):
        # Ctrl+D / Ctrl+C typed by the user → exit gracefully
        print("\n[*] Exiting...")
    except Exception as exc:
        print(f"[!] Send error: {exc}")
    finally:
        # Make sure we close the socket
        client_socket.close()


# ----------------------------------------------------------------------
# Client entry point
# ----------------------------------------------------------------------
def start_client() -> None:
    """
    Connect to the server, ask for a username, and start the send/receive
    threads.
    """
    # 1. Ask the user for the server's IP address
    server_ip = input("Enter server IP address: ").strip()

    # 2. Ask the user to pick a username
    username = input("Enter your username: ").strip()
    if not username:
        username = "Anonymous"

    # 3. Create a TCP (stream) socket
    #    AF_INET      → IPv4 addressing
    #    SOCK_STREAM  → TCP (reliable, connection‑oriented)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # 4. Connect to the server
        #    connect() establishes a TCP connection to the given address.
        client_socket.connect((server_ip, SERVER_PORT))
        print(f"[*] Connected to {server_ip}:{SERVER_PORT} as '{username}'")
        print("[*] Type your messages and press Enter to send.\n")
    except Exception as exc:
        print(f"[!] Could not connect to server: {exc}")
        return

    # 5. Start the receiver thread (daemon so it stops when the main thread ends)
    receive_thread = threading.Thread(
        target=receive_messages,
        args=(client_socket, username),
        daemon=True,
    )
    receive_thread.start()

    # 6. Start the sender (this runs on the main thread; input() blocks here)
    #    You could also put sender in its own thread — either works.
    send_messages(client_socket, username)


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
if __name__ == "__main__":
    start_client()

