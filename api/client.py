import requests
from config.settings import Config


def get_schedule(payload: dict, token: str | None = "default"):
    """
    token:
        - "default" → берём TOKEN_GLOBAL из env
        - None → вообще без авторизации (negative test)
        - str → используем переданный токен
    """

    url = f"{Config.API_URL}/v2/schedule/events"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Origin": "https://teachers.skyeng.ru",
        "Referer": "https://teachers.skyeng.ru/",
    }

    cookies = {}

    # авторизация логика
    if token == "default":
        if Config.TOKEN_GLOBAL:
            cookies["token_global"] = Config.TOKEN_GLOBAL

    elif token is None:
        # вообще без токена
        pass

    else:
        cookies["token_global"] = token

    return requests.post(url, json=payload, headers=headers, cookies=cookies)
