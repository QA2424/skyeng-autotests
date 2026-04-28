from api.client import ApiClient


class AuthAPI:

    def __init__(self):
        self.client = ApiClient()

    def get_data(self):
        return self.client.get("https://httpbin.org/get")

    def post_data(self):
        payload = {"test": "data"}
        return self.client.post("https://httpbin.org/post", json=payload)
