import pytest
from user_types import UserRecord
from user_service import create_user, validate_user
from storage import store_user, retrieve_user

def test_user_record_typed():
    user = UserRecord('John', 'john@example.com', 30)
    assert user.name == 'John'

def test_create_user_typed():
    result = create_user('Jane', 'jane@example.com', 25)
    assert result['name'] == 'Jane'

def test_validate_user_typed():
    user = create_user('Bob', 'bob@example.com', 20)
    assert validate_user(user)

def test_storage_typed():
    user = {'name': 'Alice', 'email': 'alice@example.com', 'age': 28}
    result = store_user(user)
    assert 'Alice' in result

def test_retrieve_typed():
    user = retrieve_user(1)
    assert user['name'] == 'John'
