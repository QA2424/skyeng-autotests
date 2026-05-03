#Skyeng Autotests (UI + API)

Автоматизированный тестовый проект для веб-приложения:
 https://teachers.skyeng.ru

Проект реализует тестирование UI и API функционала платформы с использованием Pytest и Selenium.

---

#Цель проекта

Проект разработан для:
- проверки стабильности UI интерфейса (логин-форма)
- проверки API расписания преподавателя
- демонстрации навыков автоматизации тестирования
- построения архитектуры Page Object Model (POM)

---

#Технологический стек

- Python 3.12+
- Pytest
- Selenium WebDriver
- Requests
- Allure Reports
- Page Object Model (POM)
- dotenv (переменные окружения)

---

#Структура проекта


skyeng-autotests/
│
├── api/ # API клиенты
│ └── client.py
│
├── config/ # конфигурация
│ └── settings.py
│
├── pages/ # Page Object Model (UI)
│ ├── base_page.py
│ └── login_page.py
│
├── tests/ # тесты
│ ├── test_api.py
│ ├── test_ui.py
│ ├── test_smoke.py
│ └── conftest.py
│
├── .env # переменные окружения
├── .env.example
├── pytest.ini
├── requirements.txt
└── README.md


---

#Установка проекта

#1. Клонирование репозитория
```bash
git clone <repo_url>
cd skyeng-autotests
2. Создание виртуального окружения
python -m venv venv
venv\Scripts\activate   # Windows
3. Установка зависимостей
pip install -r requirements.txt
Конфигурация

Все чувствительные данные хранятся в .env:

BASE_URL=https://teachers.skyeng.ru
API_URL=https://api-teachers.skyeng.ru
LOGIN=your_login
PASSWORD=your_password
TOKEN_GLOBAL=your_token

Запуск тестов
🔹 Все тесты
pytest
🔹 UI тесты
pytest -m ui
🔹 API тесты
pytest -m api
🔹 Smoke тесты
pytest -m smoke

🔹 Подробный вывод
pytest -v

Allure отчёты
Генерация отчёта:
pytest --alluredir=allure-results

Открыть отчёт:
allure serve allure-results

Что покрыто тестами
UI:
Открытие формы логина
Отображение полей username/password
Отображение кнопки логина
Проверка логин-формы
Login flow (базовый сценарий)

API:
Получение расписания преподавателя
Проверка структуры ответа
Проверка пустого payload
Проверка невалидных данных
Проверка авторизации

Проверка на ошибки
flake8

Лог успешного запуска 
pytest -v > test_result.log

Прогон тестов
pytest --alluredir=allure-results

 Примечания
Тесты используют реальные endpoints Skyeng
Авторизация через cookie token_global
Данные берутся из .env
