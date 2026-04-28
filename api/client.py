import requests


class ApiClient:

    def get(self, url: str):
        return requests.get(url)

    def post(self, url: str, json: dict):
        return requests.post(url, json=json)
