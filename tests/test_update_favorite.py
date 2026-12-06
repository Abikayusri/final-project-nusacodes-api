import allure

from data.favorite_data import UNKNOWN_FAVORITE_ID, UPDATE_NOTE


@allure.feature("Favorites")
@allure.title("PATCH /favorites/:id mengubah note")
def test_update_favorite(favorites_api, created_favorite):
    response = favorites_api.update_favorite(created_favorite["id"], UPDATE_NOTE)
    assert response.status_code == 200
    assert response.json()["data"]["attributes"]["note"] == UPDATE_NOTE["note"]
    saved = favorites_api.get_favorite_by_id(created_favorite["id"]).json()["data"]
    assert saved["attributes"]["note"] == UPDATE_NOTE["note"]


@allure.feature("Favorites")
@allure.title("PATCH /favorites/:id dengan id yang tidak ada")
def test_update_unknown_favorite(favorites_api):
    response = favorites_api.update_favorite(UNKNOWN_FAVORITE_ID, UPDATE_NOTE)
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.title("PATCH /favorites/:id tanpa token")
def test_update_favorite_without_token(favorites_api_no_token, created_favorite):
    response = favorites_api_no_token.update_favorite(created_favorite["id"], UPDATE_NOTE)
    assert response.status_code == 401
