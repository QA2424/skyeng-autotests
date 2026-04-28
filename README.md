# Skyeng Autotests (UI + API)

Автоматизированный тестовый проект для веб-приложения  
👉 https://teachers.skyeng.ru

Проект реализует UI и API автотестирование с использованием:
- Selenium WebDriver (UI)
- Requests (API)
- Pytest (test runner)
- Allure Reports (отчётность)
- Page Object Model (архитектура)

---

# Цель проекта

Проект создан для:
- проверки стабильности UI и API Skyeng Teachers
- выявления критических дефектов в логине и базовых запросах
- демонстрации навыков автоматизации тестирования (portfolio project)

---

#  Структура проекта
skyeng-autotests/
│
├── api/ # API клиенты
│ └── auth_api.py
│
├── pages/ # Page Object Model (UI)
│ ├── base_page.py
│ └── login_page.py
│
├── tests/ # Автотесты
│ ├── test_api.py # API тесты
│ ├── test_ui.py # UI тесты
│ ├── test_smoke.py # Smoke проверки
│ └── conftest.py # фикстуры pytest
│
├── config/ # конфигурация проекта
│ └── config.py
│
├── .flake8 # линтер настройки
├── pytest.ini # конфигурация pytest + markers
├── requirements.txt # зависимости
├── .env # переменные окружения (не в git)
└── README.md

---

# Установка и запуск

#1. Клонирование проекта
git clone <repo_url>
cd skyeng-autotests

#2. Создание виртуального окружения
python -m venv venv
venv\Scripts\activate   # Windows

#3. Установка зависимостей
pip install -r requirements.txt

Конфигурация

#Все чувствительные данные вынесены в .env:

BASE_URL=https://teachers.skyeng.ru
LOGIN=your_login
PASSWORD=your_password

#Запуск тестов
 Все тесты
pytest

UI тесты
pytest -m ui

API тесты
pytest -m api

Smoke тесты
pytest tests/test_smoke.py

Подробный вывод
pytest -v

 Allure отчёт
pytest --alluredir=allure-results
allure serve allure-results
 
Проверка на ошибки в коде
flake8
