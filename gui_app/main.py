
import tkinter as tk
from view import ChatView
from view import LoginView
from server_proxy_factory import ServerProxyFactory
from controller import ChatController
from tkinter import messagebox
def main():
    proxy = ServerProxyFactory.create()
    proxy.connect("127.0.0.1", 5000)
    def on_login_success(username):
        login_root.destroy()
        chat_root = tk.Tk()
        chat_view = ChatView(chat_root)
        controller = ChatController(chat_view, proxy, username)
        chat_root.mainloop()

    def handle_login(username, password, mode):
        response = proxy.send_command(f"{mode}|{username}|{password}")
        if response.startswith("OK"):
            on_login_success(username)
        else:
            messagebox.showerror("Error", response.split("|", 1)[1])

    login_root = tk.Tk()
    LoginView(login_root, handle_login)
    login_root.mainloop()

if __name__ == "__main__":
    main()