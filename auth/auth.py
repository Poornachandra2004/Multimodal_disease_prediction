import hashlib
from database.db import execute_query, fetch_data

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, role):
    try:
        pw_hash = hash_password(password)
        execute_query("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", 
                      (username, pw_hash, role))
        return True
    except Exception as e:
        return False

def authenticate_user(username, password):
    pw_hash = hash_password(password)
    user = fetch_data("SELECT * FROM users WHERE username=? AND password_hash=?", (username, pw_hash))
    if user:
        return user[0]
    return None