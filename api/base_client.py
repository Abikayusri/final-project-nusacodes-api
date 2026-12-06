import allure
import requests

from utils.config import BASE_URL


class BaseClient:
    def __init__(self, token=None):
        self.session = requests.Session()
        if token:
            self.session.headers["Authorization"] = f"Bearer token={token}"

    def request(self, method, path, attach_response=True, **kwargs):
        with allure.step(f"{method} {path}"):
            response = self.session.request(method, f"{BASE_URL}{path}", timeout=30, **kwargs)
            if attach_response:
                allure.attach(
                    response.text or "<empty body>",
                    name=f"Response {response.status_code}",
                    attachment_type=allure.attachment_type.JSON
                )
            return response
