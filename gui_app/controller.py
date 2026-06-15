
class ChatController:
    def __init__(self, view, server_proxy, username):
        self.view = view
        self.server_proxy = server_proxy
        self.username = username
        self.current_user = None

        self.server_proxy.connect("127.0.0.1", 5000)

        users = self.server_proxy.get_connected_users()
        users = [u for u in users if u != self.username]
        for user in users:
            self.view.add_user(user)

        self.view.set_send_callback(self.send_message)
        self.view.on_user_selected = self.set_current_user
        self.view.send_button.config(command=self.send_message)
        self.view.root.after(5000, self.refresh_user_list)
        self.poll_messages()

    def set_current_user(self, user):
        self.current_user = user
        self.view.clear_chat(user)
        messages = self.server_proxy.get_message_history(self.username, user)
        for msg in messages:
            self.view.display_message(user, msg["sender"], msg["content"], msg["timestamp"])

    def send_message(self):
        content = self.view.entry.get()
        if not content or not self.current_user:
            return
        self.view.entry.delete(0, 'end')
        self.view.display_message(self.current_user, self.username, content)
        self.server_proxy.send_message_to_user(self.username, self.current_user, content)

    def refresh_user_list(self):
        users = self.server_proxy.get_connected_users()
        users = [u for u in users if u != self.username]
        self.view.user_listbox.delete(0, "end")
        for user in users:
            self.view.add_user(user)
        self.view.root.after(5000, self.refresh_user_list)

    def poll_messages(self):
        if self.current_user:
            messages = self.server_proxy.get_message_history(self.username, self.current_user)
            self.view.clear_chat(self.current_user)
            for msg in messages:
                self.view.display_message(self.current_user, msg["sender"], msg["content"], msg["timestamp"])
        self.view.root.after(3000, self.poll_messages)
