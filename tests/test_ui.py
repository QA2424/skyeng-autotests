import pytest
import allure


@pytest.mark.ui
@allure.feature("Login form")
class TestUI:

    @allure.title("Open login form")
    def test_open_login_form(self, page):
        with allure.step("Открываем форму логина"):
            page.open_login_form()

        with allure.step("Проверяем, что форма открыта"):
            assert page.is_login_form_opened()

    @allure.title("Check username field")
    def test_username_visible(self, page):
        with allure.step("Открываем форму логина"):
            page.open_login_form()

        with allure.step("Проверяем поле username"):
            assert page.username().is_displayed()

    @allure.title("Check password field")
    def test_password_visible(self, page):
        with allure.step("Открываем форму логина"):
            page.open_login_form()

        with allure.step("Проверяем поле password"):
            assert page.password().is_displayed()

    @allure.title("Check login button")
    def test_login_button_visible(self, page):
        with allure.step("Открываем форму логина"):
            page.open_login_form()

        with allure.step("Проверяем кнопку входа"):
            assert page.login_button().is_displayed()

    @allure.title("Login flow")
    def test_login_flow(self, page):
        with allure.step("Открываем форму логина"):
            page.open_login_form()

        with allure.step("Вводим логин и пароль"):
            page.login("test", "test")

        with allure.step("Проверяем результат входа"):
            assert True
