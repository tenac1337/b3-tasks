"""Tests for config refactoring."""
import pytest
from config import CONFIG
from database import connect
from auth import validate
from logger import log_connection

def test_config_nested_structure():
    """Config should have nested database key."""
    assert 'database' in CONFIG
    assert CONFIG['database']['host'] == 'localhost'
    assert CONFIG['database']['port'] == 5432
    assert CONFIG['database']['user'] == 'admin'

def test_database_uses_nested_config():
    """Database should use nested CONFIG."""
    result = connect()
    assert 'admin' in result
    assert 'localhost' in result

def test_auth_uses_nested_config():
    """Auth should use nested CONFIG."""
    assert validate()

def test_logger_uses_nested_config():
    """Logger should use nested CONFIG."""
    result = log_connection()
    assert 'admin' in result
    assert 'localhost' in result

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
