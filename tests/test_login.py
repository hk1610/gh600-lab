from src.app import login


def test_login_accepts_testuser_credentials():
    assert login("testuser", "1234") is True


def test_login_rejects_testuser_with_invalid_password():
    assert login("testuser", "wrong") is False
