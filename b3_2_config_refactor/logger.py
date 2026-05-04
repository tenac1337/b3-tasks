"""Logger module using config."""
from config import CONFIG

def log_connection():
    host = CONFIG['db_host']
    user = CONFIG['db_user']
    return f"Logging connection for {user} at {host}"
