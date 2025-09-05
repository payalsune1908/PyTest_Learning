import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


@pytest.fixture(params=["chrome", "safari"], scope="class")
def init_browsers(request):
    if request.param == "chrome":
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    elif request.param == "safari":
        driver = webdriver.Safari()
    request.cls.driver = driver
    yield
    driver.quit()


@pytest.mark.usefixtures("init_browsers")
class Test_Base:
    pass


class Test_Browsers(Test_Base):

    def test_verify_title(self):
        self.driver.get("https://www.google.com")
        assert "Google" in self.driver.title
