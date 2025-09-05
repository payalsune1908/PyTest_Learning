import pytest

def m1():
    assert 100 == 100

@pytest.mark.login
def test_login():
    username = "Payal"
    assert username == "payal12"