import pytest
from selenium import webdriver
from pages.login_page import LoginPage


# ---------------- UI DRIVER ----------------

@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def page(driver):
    return LoginPage(driver)
