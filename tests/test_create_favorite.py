import allure
import pytest

from data.favorite_data import FAVORITE_DATA


@allure.feature("Favorites")
@allure.title("POST /favorites dengan airport_id dan note")
def test_create_favorite(created_favorite):
    attributes = created_favorite["attributes"]
    assert created_favorite["type"] == "favorite"
    assert attributes["airport"]["iata"] == FAVORITE_DATA["valid"]["airport_id"]
    assert attributes["note"] == FAVORITE_DATA["valid"]["note"]


@allure.feature("Favorites")
@allure.title("POST /favorites tanpa note")
def test_create_favorite_without_note(favorites_api):
    data = FAVORITE_DATA["without_note"]
    response = favorites_api.create_favorite(data)
    try:
        assert response.status_code == 201
        assert response.json()["data"]["attributes"]["airport"]["iata"] == data["airport_id"]
    finally:
        if response.status_code == 201:
            favorites_api.delete_favorite_by_id(response.json()["data"]["id"])


@allure.feature("Favorites")
@allure.title("POST /favorites dengan airport yang sudah jadi favorite")
def test_create_duplicate_favorite(favorites_api, created_favorite):
    response = favorites_api.create_favorite(FAVORITE_DATA["valid"])
    assert response.status_code == 422


@allure.feature("Favorites")
@allure.title("POST /favorites dengan data tidak valid: {case}")
@pytest.mark.parametrize("case", ["invalid_airport", "missing_airport"])
def test_create_favorite_invalid(favorites_api, case):
    response = favorites_api.create_favorite(FAVORITE_DATA[case])
    assert response.status_code == 422
    assert response.json()["errors"][0]["status"] == "422"


@allure.feature("Favorites")
@allure.title("POST /favorites tanpa token")
def test_create_favorite_without_token(favorites_api_no_token):
    response = favorites_api_no_token.create_favorite(FAVORITE_DATA["valid"])
    assert response.status_code == 401
