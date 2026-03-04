import socket
import threading
import tkinter as tk
from tkinter import scrolledtext
import queue
from common.config import HOST, PORT, BUFFER_SIZE, ENCODING


def start_gui():

    # ---------------- LOGIN WINDOW ----------------
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("300x150")
    login_window.configure(bg="#1e1e1e")

    username_var = tk.StringVar()

    tk.Label(login_window, text="Enter Username",
             bg="#1e1e1e", fg="white",
             font=("Arial", 12)).pack(pady=10)

    tk.Entry(login_window, textvariable=username_var,
             font=("Arial", 12)).pack(pady=5)

    def connect_to_server():
        username = username_var.get().strip()
        if username == "":
            return

        login_window.destroy()
        open_chat_window(username)

    tk.Button(login_window, text="Join Chat",
              bg="#4CAF50", fg="white",
              font=("Arial", 11),
              command=connect_to_server).pack(pady=10)

    login_window.mainloop()


# ---------------- MAIN CHAT WINDOW ----------------
def open_chat_window(username):

    window = tk.Tk()
    window.title(f"Chat - {username}")
    window.geometry("700x500")
    window.configure(bg="#2b2b2b")

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    message_queue = queue.Queue()

    # Send username first
    client_socket.send(username.encode(ENCODING))

    # -------- LEFT SIDE (CHAT AREA) --------
    left_frame = tk.Frame(window, bg="#2b2b2b")
    left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    chat_area = scrolledtext.ScrolledText(
        left_frame,
        wrap=tk.WORD,
        bg="#1e1e1e",
        fg="white",
        font=("Consolas", 11)
    )
    chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    chat_area.config(state='disabled')

    # -------- RIGHT SIDE (ONLINE USERS) --------
    right_frame = tk.Frame(window, width=200, bg="#252526")
    right_frame.pack(side=tk.RIGHT, fill=tk.Y)

    tk.Label(right_frame, text="Online Users",
             bg="#252526", fg="white",
             font=("Arial", 12, "bold")).pack(pady=10)

    users_listbox = tk.Listbox(
        right_frame,
        bg="#1e1e1e",
        fg="white",
        font=("Arial", 11)
    )
    users_listbox.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

    # -------- RECEIVE THREAD --------
    def receive_messages():
        while True:
            try:
                message = client_socket.recv(BUFFER_SIZE).decode(ENCODING)
                if not message:
                    break
                message_queue.put(message)
            except:
                break

    # -------- PROCESS QUEUE --------
    def process_queue():
        while not message_queue.empty():
            message = message_queue.get()

            # If message is user list update
            if message.startswith("__USERS__:"):
                users = message.replace("__USERS__:", "").split(",")
                users_listbox.delete(0, tk.END)
                for user in users:
                    users_listbox.insert(tk.END, user)
            else:
                chat_area.config(state='normal')
                chat_area.insert(tk.END, message + "\n")
                chat_area.config(state='disabled')
                chat_area.yview(tk.END)

        window.after(100, process_queue)

    # -------- SEND MESSAGE --------
    def send_message():
        message = message_entry.get().strip()
        if message == "":
            return
        client_socket.send(message.encode(ENCODING))
        message_entry.delete(0, tk.END)

    # -------- BOTTOM INPUT --------
    bottom_frame = tk.Frame(left_frame, bg="#2b2b2b")
    bottom_frame.pack(padx=10, pady=10, fill=tk.X)

    message_entry = tk.Entry(
        bottom_frame,
        font=("Arial", 12),
        bg="#3c3f41",
        fg="white",
        insertbackground="white"
    )
    message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

    send_button = tk.Button(
        bottom_frame,
        text="Send",
        bg="#007acc",
        fg="white",
        font=("Arial", 11),
        command=send_message
    )
    send_button.pack(side=tk.RIGHT)

    threading.Thread(target=receive_messages, daemon=True).start()
    window.after(100, process_queue)

    window.mainloop()


if __name__ == "__main__":
    start_gui()