# 💬 Mini Chat Application (TCP Multi-Client Chat System)

A multi-client chat application built using Python sockets, multithreading, and Tkinter GUI.

This project demonstrates real-world system design concepts including thread safety, modular structure, and client-server communication.

---

## 🚀 Features

- Multi-client TCP server
- Thread-safe shared client management using `threading.Lock`
- Modern dark-themed GUI
- Login popup window
- Online users panel
- Queue-based thread-safe GUI updates
- Logging system for server and client
- Clean modular folder structure

---

## 🛠 Technologies Used

- Python 3
- socket (TCP communication)
- threading
- tkinter (GUI)
- queue (Thread-safe communication)
- logging

---

## 📁 Project Structure

```
mini_chat/
│
├── client/
│   ├── client_gui.py
│   └── client.py
│
├── server/
│   ├── server.py
│   
├── common/
│   ├── config.py
│   └── logger_config.py
│
├── logs/
│   ├── server.log
│   └── client.log
│
├── server_running.png
├── login_window.png
├── chat_window1.png
├── chat_window2.png
│
└── README.md
```

---

## ⚙️ How to Run

### 1️⃣ Start Server

From project root:

```bash
python -m server.server
```

---

### 2️⃣ Start Client GUI

In a new terminal:

```bash
python -m client.client_gui
```

Open multiple clients to test multi-user chat.

---

## 🧠 Architecture Overview

- Server uses multithreading to handle multiple clients.
- Shared dictionary `{client_socket: username}` protected using `threading.Lock`.
- GUI client uses a background receive thread.
- `queue.Queue()` ensures thread-safe communication between receive thread and GUI.
- Server broadcasts updated online users list on connect/disconnect.

---

## 🔐 Thread Safety Design

- Lock used while adding/removing clients.
- Broadcast operations protected using synchronization.
- GUI updates handled only in main thread.
- Background thread never directly modifies UI.
- Queue used to safely pass messages to GUI thread.

---

## 📸 Screenshots

### 🖥 Server Running

![Server Running](server_running.png)

---

### 🔐 Login Window

![Login Window](login_window.png)

---

### 💬 Chat Window - User 1

![Chat Window 1](chat_window1.png)

---

### 💬 Chat Window - User 2

![Chat Window 2](chat_window2.png)

---

## 📌 Future Improvements

- Private messaging (@username)
- Message timestamps
- Chat history persistence
- Authentication system
- Encryption (SSL/TLS)
- Docker deployment

---

## 📄 Status

This project is complete and demonstrates practical implementation of a multithreaded client-server architecture with GUI integration and proper synchronization techniques.
