import socket
import threading
from common.config import HOST, PORT, BUFFER_SIZE, ENCODING
from common.logger_config import setup_logger

logger = setup_logger("server", "server.log")

# Shared dictionary: {client_socket: username}
clients = {}
lock = threading.Lock()

# ---------------- SEND USER LIST ----------------
def send_user_list():
    with lock:
        user_list = ",".join(clients.values())
        message = f"__USERS__:{user_list}"

        for client in clients:
            try:
                client.send(message.encode(ENCODING))
            except:
                pass


# ---------------- HANDLE CLIENT ----------------
def handle_client(client_socket, address):
    try:
        # 1️⃣ Ask for username
        client_socket.send("Enter your username: ".encode(ENCODING))
        username = client_socket.recv(BUFFER_SIZE).decode(ENCODING).strip()

        if not username:
            client_socket.close()
            return

        # 2️⃣ Store client safely
        with lock:
            clients[client_socket] = username

        logger.info(f"{username} connected from {address}")

        # Notify others
        broadcast(f"{username} joined the chat.", client_socket)

        # Send updated user list
        send_user_list()

        # 3️⃣ Chat loop
        while True:
            data = client_socket.recv(BUFFER_SIZE)

            if not data:
                break

            message = data.decode(ENCODING)
            formatted_message = f"{username}: {message}"

            logger.info(formatted_message)

            broadcast(formatted_message, client_socket)

    except Exception as e:
        logger.error(f"Error with {address}: {e}")

    finally:
        # 4️⃣ Remove client safely
        with lock:
            removed_username = clients.pop(client_socket, None)

        if removed_username:
            broadcast(f"{removed_username} left the chat.", client_socket)
            logger.info(f"{removed_username} disconnected.")

            # Update user list after removal
            send_user_list()

        client_socket.close()


# ---------------- BROADCAST ----------------
def broadcast(message, sender_socket):
    with lock:
        for client in clients:
            if client != sender_socket:
                try:
                    client.send(message.encode(ENCODING))
                except:
                    pass


# ---------------- START SERVER ----------------
def start_server():
    server_socket = None

    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        logger.info(f"Chat server started on {HOST}:{PORT}")
        logger.info("Waiting for connections...")

        while True:
            client_socket, address = server_socket.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, address),
                daemon=True
            )
            thread.start()

    except Exception as e:
        logger.error(f"Server error: {e}")

    finally:
        if server_socket:
            server_socket.close()
            logger.info("Server socket closed.")


if __name__ == "__main__":
    start_server()