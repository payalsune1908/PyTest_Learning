import pytest

@pytest.mark.login
def test_m1():
    a = 3
    b = 5
    assert a + 2 == 5

def test_m2():
    assert True

def test_m3():
    name = "Prisha"
    assert name.upper() == "PRISHA"

@pytest.mark.login
def test_m4():
    assert False

def test_m5():
    assert 2+5 == 3

@pytest.mark.login
def test_login():
    username = "Payal"
    assert username == "payal12"