import allure

from data.favorite_data import FAVORITE_DATA, UNKNOWN_FAVORITE_ID


@allure.feature("Favorites")
@allure.title("GET /favorites/:id dengan id yang ada")
def test_get_favorite_by_id(favorites_api, created_favorite):
    response = favorites_api.get_favorite_by_id(created_favorite["id"])
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["id"] == created_favorite["id"]
    assert data["attributes"]["airport"]["iata"] == FAVORITE_DATA["valid"]["airport_id"]
    assert data["attributes"]["note"] == FAVORITE_DATA["valid"]["note"]


@allure.feature("Favorites")
@allure.title("GET /favorites/:id dengan id yang tidak ada")
def test_get_favorite_by_unknown_id(favorites_api):
    response = favorites_api.get_favorite_by_id(UNKNOWN_FAVORITE_ID)
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.title("GET /favorites/:id tanpa token")
def test_get_favorite_by_id_without_token(favorites_api_no_token, created_favorite):
    response = favorites_api_no_token.get_favorite_by_id(created_favorite["id"])
    assert response.status_code == 401
