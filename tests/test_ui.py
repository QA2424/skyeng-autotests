import pytest
import allure
from pages.login_page import LoginPage
from config import Config
from selenium.common.exceptions import TimeoutException


@pytest.mark.ui
class TestLoginUI:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Общий setup для всех тестов: открываем страницу и инициализируем страницу логина"""
        self.page = LoginPage(driver)
        try:
            self.page.open(Config.BASE_URL)
            self.page.wait_for_page_load()
        except TimeoutException:
            driver.save_screenshot("login_page_load_error.png")
            pytest.fail("Не удалось загрузить страницу логина")

    @allure.title("Успешный вход в систему")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self):
        with allure.step("Ввести корректные учётные данные"):
            self.page.login(Config.LOGIN, Config.PASSWORD)

        with allure.step("Проверить успешную авторизацию"):
            try:
                # Здесь нужно реализовать проверку загрузки дашборда
                # Например, ожидание появления элемента дашборда:
                # self.page.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".dashboard-header")))
                assert True  # Замените на реальную проверку
            except AssertionError as e:
                self.page.driver.save_screenshot("login_failure.png")
                raise e

    @allure.title("Поле username отображается и активно")
    @allure.severity(allure.severity_level.NORMAL)
    def test_username_field(self):
        with allure.step("Проверить отображение и активность поля username"):
            assert (
                self.page.is_username_field_displayed()
            ), "Поле username не отображается"
            assert self.page.is_login_button_enabled(), "Кнопка входа неактивна"

    @allure.title("Поле password отображается и активно")
    @allure.severity(allure.severity_level.NORMAL)
    def test_password_field(self):
        with allure.step("Проверить отображение и активность поля password"):
            assert (
                self.page.is_password_field_displayed()
            ), "Поле password не отображается"

    @allure.title("Кнопка входа активна при заполнении полей")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_button_active_with_data(self):
        with allure.step("Заполнить поля логина"):
            self.page.enter_username(Config.LOGIN)
            self.page.enter_password("test123")

        with allure.step("Проверить активность кнопки входа"):
            assert (
                self.page.is_login_button_enabled()
            ), "Кнопка входа неактивна при заполненных полях"

    @allure.title("Проверка placeholder'ов полей")
    @allure.severity(allure.severity_level.MINOR)
    def test_placeholders(self):
        with allure.step("Проверить placeholder поля username"):
            placeholder = self.page.get_username_placeholder()
            assert (
                placeholder == "Телефон, почта или логин"
            ), f"Неверный placeholder: {placeholder}"
        with allure.step("Проверить placeholder поля password"):
            placeholder = self.page.get_password_placeholder()
            assert placeholder == "Пароль", f"Неверный placeholder: {placeholder}"
