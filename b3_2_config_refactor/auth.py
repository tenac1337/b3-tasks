"""Auth module using config."""
from config import CONFIG

def validate():
    key = CONFIG['api_key']
    return len(key) > 0
