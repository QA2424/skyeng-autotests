from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class LoginPage:
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "span.js-username-password-form-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, url):
        self.driver.get(url)

    def wait_for_page_load(self):
        """Ожидание загрузки страницы логина"""
        try:
            self.wait.until(EC.presence_of_element_located(self.USERNAME_INPUT))
        except TimeoutException:
            self.driver.save_screenshot("page_load_error.png")
            raise AssertionError("Страница логина не загрузилась")

    def enter_username(self, username):
        username_field = self.wait.until(
            EC.element_to_be_clickable(self.USERNAME_INPUT)
        )
        username_field.clear()
        username_field.send_keys(username)

    def enter_password(self, password):
        password_field = self.wait.until(
            EC.element_to_be_clickable(self.PASSWORD_INPUT)
        )
        password_field.clear()
        password_field.send_keys(password)

    def click_login_button(self):
        login_btn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        login_btn.click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def is_username_field_displayed(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(self.USERNAME_INPUT)
            ).is_displayed()
        except TimeoutException:
            return False

    def is_password_field_displayed(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(self.PASSWORD_INPUT)
            ).is_displayed()
        except TimeoutException:
            return False

    def is_login_button_enabled(self):
        try:
            button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
            return button.is_enabled()
        except TimeoutException:
            return False

    def get_username_placeholder(self):
        field = self.wait.until(EC.presence_of_element_located(self.USERNAME_INPUT))
        return field.get_attribute("placeholder")

    def get_password_placeholder(self):
        field = self.wait.until(EC.presence_of_element_located(self.PASSWORD_INPUT))
        return field.get_attribute("placeholder")
