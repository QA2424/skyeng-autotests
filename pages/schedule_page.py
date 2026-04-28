from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class SchedulePage(BasePage):

    #  уникальный локатор (если есть data-testid — используй его)
    SCHEDULE_TITLE = (
        By.XPATH,
        "//h1[contains(translate(text(),"
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'"
        "),'schedule')]",
    )

    def is_opened(self) -> bool:
        """
        Проверяет, что страница расписания открыта:
        1. URL содержит 'schedule'
        2. Заголовок страницы отображается
        """
        try:
            # 1. Проверяем URL отдельно (с ожиданием)
            WebDriverWait(self.driver, 10).until(
                lambda d: "schedule" in d.current_url.lower()
            )

            # 2. Проверяем наличие заголовка
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.SCHEDULE_TITLE)
            )

            return element.is_displayed()

        except Exception:
            return False
