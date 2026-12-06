from api.base_client import BaseClient
from utils.http_method import HttpMethod


class TokensApi(BaseClient):
    def create_token(self, data):
        return self.request(HttpMethod.POST, "/tokens", attach_response=False, data=data)
