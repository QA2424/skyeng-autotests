from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):

    LOGIN_BTN = (By.CSS_SELECTOR, "[data-testid='cms-header-login']")

    def go_to_login_page(self):
        self.click(self.LOGIN_BTN)
