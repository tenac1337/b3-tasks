import pytest
from status import Status
from user import get_user_status, filter_active_users
from validator import is_valid_status
from report import generate_status_report

def test_status_is_enum():
    assert isinstance(Status.ACTIVE, Status)

def test_user_returns_enum():
    result = get_user_status(1)
    assert isinstance(result, Status)

def test_filter_uses_enum():
    users = [{'id': 1, 'status': Status.ACTIVE}, {'id': 2, 'status': Status.INACTIVE}]
    result = filter_active_users(users)
    assert len(result) == 1

def test_validator_accepts_enum():
    assert is_valid_status(Status.ACTIVE)

def test_report_uses_enum():
    users = [{'id': 1, 'status': Status.ACTIVE}, {'id': 2, 'status': Status.ACTIVE}, {'id': 3, 'status': Status.INACTIVE}]
    result = generate_status_report(users)
    assert result == 2
