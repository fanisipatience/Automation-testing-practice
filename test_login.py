from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from login_page import LoginPage
import pytest


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")  # run without a visible window
    options.add_argument("--window-size=1920,1080")  # headless still needs a screen size defined

    chrome_driver = webdriver.Chrome(options=options)
    yield chrome_driver
    chrome_driver.quit()


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area" in login_page.get_flash_message()


def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("tomsmith", "wrongpassword")

    assert "Your password is invalid" in login_page.get_flash_message()