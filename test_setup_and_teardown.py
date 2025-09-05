import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = None

@pytest.fixture(scope="module")
def setup():
    global driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.implicitly_wait(10)
    driver.delete_all_cookies()
    driver.get("https://www.google.com")
    yield
    driver.quit()

@pytest.mark.usefixtures("setup")
def test_verify_title():
    assert "Google" in driver.title

@pytest.mark.usefixtures("setup")
def test_verify_url():
    assert "www.google123.com" in driver.current_url
