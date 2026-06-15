
import socket
import threading
import json
import os
import datetime
import logging
import logging.config
from command_processor import process_command

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger()

DATA_FILE = os.path.join(os.path.dirname(__file__), "chat_data.json")

users = {}
messages = []
logged_in_users = set()

def load_data():
    global users, messages
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                users.update(data.get("users", {}))
                messages.extend(data.get("messages", []))
                logger.info("Data loaded successfully.")
    except Exception as e:
        logger.error(f"Failed to load data: {e}")

def save_data():
    try:
        with open(DATA_FILE, "w") as f:
            json.dump({"users": users, "messages": messages}, f)
            logger.debug("Data saved.")
    except Exception as e:
        logger.error(f"Failed to save data: {e}")

def handle_client(client_socket, addr):
    logger.info(f"[NEW CONNECTION] {addr} connected.")
    try:
        while True:
            data = client_socket.recv(1024).decode('utf-8')
            if not data:
                break
            logger.debug(f"[RECEIVED] {data}")
            response = process_command(data, users, messages, save_data, logged_in_users)

            client_socket.send(response.encode('utf-8'))
    except Exception as e:
        logger.error(f"[ERROR] Client {addr}: {e}")
    finally:
        client_socket.close()
        logger.info(f"[DISCONNECTED] {addr} disconnected.")

def start_server(host='0.0.0.0', port=5000):
    load_data()
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind((host, port))
        server_socket.listen()
        logger.info(f"[LISTENING] Server started on {host}:{port}")
    except OSError as e:
        logger.error(f"Port binding failed: {e}")
        return

    try:
        while True:
            client_socket, addr = server_socket.accept()
            thread = threading.Thread(target=handle_client, args=(client_socket, addr))
            thread.start()
    except KeyboardInterrupt:
        logger.info("[SHUTDOWN] Server stopped manually.")
    finally:
        server_socket.close()

if __name__ == "__main__":
    try:
        start_server()
    except Exception as e:
        logger.exception(f"Unhandled exception in server: {e}")
