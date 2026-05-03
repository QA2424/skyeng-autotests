from selenium.webdriver.common.by import By
from config.settings import Config
from pages.base_page import BasePage


class LoginPage(BasePage):

    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-testid='cms-header-login']")
    LOGIN_LINK = (By.CSS_SELECTOR, ".js-send-otp-form-to-username-password")
    USERNAME = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD = (By.CSS_SELECTOR, "input[name='password']")
    SUBMIT = (By.CSS_SELECTOR, ".js-username-password-form-button")

    def open_login_form(self):
        self.driver.get(Config.BASE_URL)
        self.click(self.LOGIN_BUTTON)
        self.click(self.LOGIN_LINK)

    def username(self):
        return self.find(self.USERNAME)

    def password(self):
        return self.find(self.PASSWORD)

    def login_button(self):
        return self.find(self.SUBMIT)

    def login(self, user, password):
        self.username().send_keys(user)
        self.password().send_keys(password)
        self.login_button().click()

    def is_login_form_opened(self):
        return self.username().is_displayed()
