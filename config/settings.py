import os
from dotenv import load_dotenv

load_dotenv()


def get_env(name: str, required: bool = True, default=None):
    value = os.getenv(name, default)

    if required and not value:
        raise ValueError(f"Не найдена переменная окружения: {name}")

    return value


class Config:
    BASE_URL = get_env("BASE_URL")
    API_URL = get_env("API_URL")

    LOGIN = get_env("LOGIN")
    PASSWORD = get_env("PASSWORD")

    TOKEN_GLOBAL = get_env("TOKEN_GLOBAL", required=False, default="")
