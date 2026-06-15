
from shared.models import Message
import socket
from typing import List
import json

class ServerProxy:
    def connect(self, host, port) -> bool:
        pass

    def get_connected_users(self) -> List[str]:
        pass

    def send_message_to_user(self, sender: str, user: str, message: str) -> None:
        pass

    def get_message_history(self, user1: str, user2: str) -> List[Message]:
        pass

    def send_command(self, command: str) -> str:
        pass

class SocketServerProxy(ServerProxy):
    def __init__(self):
        self.connection = None

    def connect(self, host, port) -> bool:
        self.connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connection.connect((host, port))
        return True

    def send_command(self, command: str) -> str:
        self.connection.send(command.encode('utf-8'))
        return self.connection.recv(4096).decode('utf-8')

    def get_connected_users(self) -> List[str]:
        response = self.send_command("GetUsers")
        if response.startswith("OK|"):
            return response[3:].split("|")
        return []

    def send_message_to_user(self, sender: str, user: str, message: str) -> None:
        self.send_command(f"SendMsg|{sender}|{user}|{message}")

    def get_message_history(self, user1: str, user2: str) -> List[Message]:
        response = self.send_command(f"GetMessages|{user1}|{user2}")
        if response.startswith("OK|"):
            try:
                return json.loads(response[3:])
            except json.JSONDecodeError:
                return []
        return []
