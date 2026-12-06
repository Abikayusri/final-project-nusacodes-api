import allure
import pytest

from data.token_data import TOKEN_DATA
from utils.config import AG_TOKEN


@allure.feature("Tokens")
@allure.title("POST /tokens dengan email dan password valid")
def test_create_token(tokens_api):
    response = tokens_api.create_token(TOKEN_DATA["valid"])
    assert response.status_code == 200
    assert response.json()["token"] == AG_TOKEN


@allure.feature("Tokens")
@allure.title("POST /tokens dengan data tidak valid: {case}")
@pytest.mark.parametrize("case", ["wrong_password", "unregistered_email"])
def test_create_token_invalid(tokens_api, case):
    response = tokens_api.create_token(TOKEN_DATA[case])
    assert response.status_code == 401
    assert "token" not in response.json()
