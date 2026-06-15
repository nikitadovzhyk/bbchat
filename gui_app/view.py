import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class ChatView:
    def __init__(self, root):
        self.root = root
        self.root.title("BBChat")
        self.root.geometry("1000x600")
        self.root.configure(bg="#1e1e2f")

        self.chat_tabs = {}
        self.open_chats = set()
        self.on_user_selected = lambda user: None
        self.send_callback = lambda: None

        self.user_listbox = tk.Listbox(self.root, bg="#25293c", fg="white", font=("Segoe UI", 11))
        self.user_listbox.grid(row=0, column=0, rowspan=3, sticky="ns", padx=10, pady=10)
        self.user_listbox.bind("<<ListboxSelect>>", self.user_selected)

        self.tab_control = ttk.Notebook(self.root)
        self.tab_control.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.entry = tk.Entry(self.root, width=60, font=("Segoe UI", 12), bg="#3a3f58", fg="#ffffff", insertbackground="white", relief=tk.FLAT)
        self.entry.grid(row=1, column=1, padx=10, pady=10, sticky='w')
        self.entry.bind("<Return>", lambda event: self.send_callback())

        self.send_button = tk.Button(self.root, text="Send", bg="#3a3f58", fg="white", font=("Segoe UI", 11, "bold"), relief=tk.FLAT)
        self.send_button.grid(row=1, column=1, sticky='e', padx=10)

        self.typing_label = tk.Label(self.root, text="", fg="lightgray", bg="#1e1e2f", font=("Segoe UI", 9))
        self.typing_label.grid(row=2, column=1)

    def set_send_callback(self, func):
        self.send_callback = func

    def user_selected(self, event):
        selection = event.widget.curselection()
        if selection:
            index = selection[0]
            username = event.widget.get(index)
            self.on_user_selected(username)

    def add_user(self, username):
        if username not in self.user_listbox.get(0, tk.END):
            self.user_listbox.insert(tk.END, username)

    def clear_chat(self, username):
        if username in self.chat_tabs:
            tab, text_widget = self.chat_tabs[username]
            text_widget.delete("1.0", tk.END)

    def display_message(self, username, sender, message, timestamp=None):
        if username not in self.chat_tabs:
            tab = tk.Frame(self.tab_control, bg="#2e2e3e")
            text_widget = tk.Text(tab, bg="#2e2e3e", fg="white", font=("Segoe UI", 11), wrap="word", relief=tk.FLAT)
            text_widget.pack(expand=True, fill="both")
            self.tab_control.add(tab, text=username)
            self.chat_tabs[username] = (tab, text_widget)
        else:
            _, text_widget = self.chat_tabs[username]
        if not timestamp:
            timestamp = datetime.now().strftime("%H:%M")
        text_widget.insert(tk.END, f"[{timestamp}] {sender}: {message}\n")
        text_widget.see(tk.END)


class LoginView:
    def __init__(self, root, login_callback):
        self.root = root
        self.root.title("Login or Register")
        self.root.geometry("250x150")
        self.login_callback = login_callback

        tk.Label(root, text="Welcome to BBChat!").pack(pady=10)
        tk.Button(root, text="Login", command=self.show_login_window).pack(pady=5)
        tk.Button(root, text="Register", command=self.show_register_window).pack(pady=5)

    def show_login_window(self):
        self.popup = tk.Toplevel(self.root)
        self.popup.title("Login")
        self.popup.geometry("300x200")
        self.popup.grab_set()

        tk.Label(self.popup, text="Username:").pack(pady=5)
        self.username_entry = tk.Entry(self.popup)
        self.username_entry.pack()

        tk.Label(self.popup, text="Password:").pack(pady=5)
        self.password_entry = tk.Entry(self.popup, show="*")
        self.password_entry.pack()

        tk.Button(self.popup, text="Login", command=self.try_login).pack(pady=10)

    def show_register_window(self):
        self.popup = tk.Toplevel(self.root)
        self.popup.title("Register")
        self.popup.geometry("300x250")
        self.popup.grab_set()

        tk.Label(self.popup, text="Username:").pack(pady=5)
        self.reg_username_entry = tk.Entry(self.popup)
        self.reg_username_entry.pack()

        tk.Label(self.popup, text="Password:").pack(pady=5)
        self.reg_password_entry = tk.Entry(self.popup, show="*")
        self.reg_password_entry.pack()

        tk.Label(self.popup, text="Confirm Password:").pack(pady=5)
        self.reg_confirm_entry = tk.Entry(self.popup, show="*")
        self.reg_confirm_entry.pack()

        tk.Button(self.popup, text="Register", command=self.try_register).pack(pady=10)

    def try_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not username or not password:
            messagebox.showerror("Error", "All fields are required.")
            return
        self.popup.destroy()
        self.login_callback(username, password, "Login")

    def try_register(self):
        username = self.reg_username_entry.get()
        password = self.reg_password_entry.get()
        confirm = self.reg_confirm_entry.get()
        if not username or not password or not confirm:
            messagebox.showerror("Error", "All fields are required.")
            return
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return
        self.popup.destroy()
        self.login_callback(username, password, "Register")
