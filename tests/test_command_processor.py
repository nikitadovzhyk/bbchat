import pytest
from server_app.command_processor import process_command

@pytest.fixture
def setup_data():
    users = {}
    messages = []
    logged_in_users = set()
    save_mock = lambda: None
    return users, messages, save_mock, logged_in_users

def test_register_user_success(setup_data):
    users, messages, save, logged_in_users = setup_data
    result = process_command("Register|Alice|password123", users, messages, save, logged_in_users)
    assert result == "OK|User registered"
    assert "Alice" in users

def test_register_existing_user(setup_data):
    users, messages, save, logged_in_users = setup_data
    users["Alice"] = "password123"
    result = process_command("Register|Alice|password123", users, messages, save, logged_in_users)
    assert result == "ERROR|Username already exists"

def test_login_success(setup_data):
    users, messages, save, logged_in_users = setup_data
    users["Bob"] = "securepass"
    result = process_command("Login|Bob|securepass", users, messages, save, logged_in_users)
    assert result == "OK|Login successful"  # 🔧 Fixed expected result
    assert "Bob" in logged_in_users

def test_login_wrong_password(setup_data):
    users, messages, save, logged_in_users = setup_data
    users["Charlie"] = "correctpass"
    result = process_command("Login|Charlie|wrongpass", users, messages, save, logged_in_users)
    assert result == "ERROR|Incorrect password"
    assert "Charlie" not in logged_in_users

def test_malformed_command_returns_error(setup_data):
    users, messages, save, logged_in_users = setup_data
    result = process_command("InvalidCommandWithoutDelimiter", users, messages, save, logged_in_users)
    assert result.startswith("ERROR")  # 🔧 Now checking return string instead of exception
