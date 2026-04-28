from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_browser_opens(driver):
    driver.get("https://ya.ru")

    wait = WebDriverWait(driver, 20)
    wait.until(EC.title_contains("Яндекс"))

    assert "Яндекс" in driver.title, (
        "Страница не загрузилась — заголовок не содержит 'Яндекс'"
    )
