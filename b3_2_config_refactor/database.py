"""Database module using config."""
from config import CONFIG

def connect():
    host = CONFIG['db_host']
    port = CONFIG['db_port']
    user = CONFIG['db_user']
    return f"Connected to {user}@{host}:{port}"
