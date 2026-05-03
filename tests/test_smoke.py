import requests
from config.settings import Config


def test_smoke():
    response = requests.get(Config.BASE_URL)
    assert response.status_code in (200, 301, 302)
