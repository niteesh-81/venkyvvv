import json
import os

DATA_FILE = "media_data.json"
USERS_FILE = "users_data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def register_user(username, password):
    users = load_users()
    if username in users:
        return False, "Username already exists"
    users[username] = password
    save_users(users)
    return True, "User registered successfully"

def authenticate_user(username, password):
    users = load_users()
    if username in users and users[username] == password:
        return True
    return False

def add_media(title, url, category, media_type):
    data = load_data()
    item = {
        "title": title,
        "url": url,
        "category": category,
        "type": media_type
    }
    data.append(item)
    save_data(data)

def delete_media(index):
    data = load_data()
    if 0 <= index < len(data):
        data.pop(index)
        save_data(data)
    return data
