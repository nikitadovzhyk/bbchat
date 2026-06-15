import datetime
import json
import logging

logger = logging.getLogger(__name__)

def process_command(data, users, messages, save_callback, logged_in_users):
    try:
        parts = data.strip().split('|')
        if not parts or len(parts) < 1:
            return "ERROR|Empty command"

        command = parts[0]
        args = parts[1:]

        if command == "Register":
            if len(args) != 2:
                return "ERROR|Invalid arguments for Register"
            username, password = args
            if username in users:
                return "ERROR|Username already exists"
            users[username] = password
            save_callback()
            return "OK|User registered"

        if command == "Login":
            if len(args) != 2:
                return "ERROR|Invalid arguments for Login"
            username, password = args
            if username not in users:
                logger.error(f"Login failed: user '{username}' does not exist")
                return "ERROR|User does not exist"
            if users[username] != password:
                logger.error(f"Login failed: incorrect password for user '{username}'")
                return "ERROR|Incorrect password"
            if username in logged_in_users:
                logger.error(f"Login attempt blocked: user '{username}' is already logged in")
                return "ERROR|User already logged in"
            logged_in_users.add(username)
            logger.info(f"User '{username}' logged in successfully")
            return "OK|Login successful"

        elif command == "SendMsg":
            if len(args) != 3:
                return "ERROR|Invalid arguments for SendMsg"
            sender, receiver, content = args
            if sender not in users or receiver not in users:
                return "ERROR|Sender or receiver does not exist"
            messages.append({
                'sender': sender,
                'receiver': receiver,
                'content': content,
                'timestamp': datetime.datetime.now().strftime("%H:%M")
            })
            save_callback()
            return "OK|Message stored"

        elif command == "GetMessages":
            if len(args) != 2:
                return "ERROR|Invalid arguments for GetMessages"
            user1, user2 = args
            filtered = [m for m in messages if (
                (m['sender'] == user1 and m['receiver'] == user2) or
                (m['sender'] == user2 and m['receiver'] == user1)
            )]
            return "OK|" + json.dumps(filtered)

        elif command == "GetUsers":
            return "OK|" + "|".join(users.keys())

        elif command == "FindMessage":
            if len(args) != 1:
                return "ERROR|Invalid arguments for FindMessage"
            search_text = args[0]
            for m in messages:
                if search_text.lower() in m['content'].lower():
                    return f"OK|Found: {m['sender']}->{m['receiver']}: {m['content']}"
            return "OK|No match"

        else:
            return "ERROR|Unknown command"

    except Exception as e:
        logger.exception("Unexpected error while processing command")
        return f"ERROR|Unexpected error: {str(e)}"
