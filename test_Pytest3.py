import pytest

def test_m1():
    a = 3
    b = 5
    assert a + 2 == 5

def test_m2():
    assert True

@pytest.mark.login
def test_login():
    name = "Prisha"
    assert name.upper() == "PRISHA"
