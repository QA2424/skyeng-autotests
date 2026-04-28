import pytest
import allure
from requests import Response
from api.auth_api import AuthAPI


@pytest.mark.api
@allure.story("API: Аутентификация и базовые запросы")
class TestAPI:

    @pytest.fixture(autouse=True)
    def setup(self) -> None:
        """Инициализация API-клиента перед каждым тестом"""
        self.api = AuthAPI()

    @allure.title("GET запрос успешен")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_status(self) -> None:
        with allure.step("Выполнить GET запрос"):
            response: Response = self.api.get_data()

        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}. "
                f"Ответ: {response.text[:200]}"
            )

    @allure.title("GET возвращает JSON")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_json(self) -> None:
        with allure.step("Выполнить GET запрос"):
            response: Response = self.api.get_data()

        with allure.step("Попытаться распарсить JSON"):
            try:
                data = response.json()
            except ValueError:
                pytest.fail(f"Ответ не JSON: {response.text[:300]}")

        with allure.step("Проверить структуру ответа"):
            assert isinstance(data, dict), "Ответ не является JSON объектом"

    @allure.title("POST запрос успешен")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_post_status(self) -> None:
        with allure.step("Выполнить POST запрос"):
            response: Response = self.api.post_data()

        with allure.step("Проверить статус код 200"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}. "
                f"Ответ: {response.text[:200]}"
            )

    @allure.title("POST возвращает JSON")
    @allure.severity(allure.severity_level.NORMAL)
    def test_post_json(self) -> None:
        with allure.step("Выполнить POST запрос"):
            response: Response = self.api.post_data()

        with allure.step("Попытаться распарсить JSON"):
            try:
                data = response.json()
            except ValueError:
                pytest.fail(f"Ответ не JSON: {response.text[:300]}")

        with allure.step("Проверить структуру ответа"):
            assert isinstance(data, dict), "Ответ не является JSON объектом"

    @allure.title("Проверка заголовка Content-Type")
    @allure.severity(allure.severity_level.MINOR)
    def test_headers(self) -> None:
        with allure.step("Выполнить GET запрос"):
            response: Response = self.api.get_data()

        with allure.step("Проверить Content-Type"):
            content_type: str = response.headers.get("Content-Type", "")

            assert "application/json" in content_type, (
                f"Content-Type невалидный: {content_type}"
            )
