import allure

from data.favorite_data import UNKNOWN_FAVORITE_ID


@allure.feature("Favorites")
@allure.title("DELETE /favorites/:id menghapus favorite")
def test_delete_favorite(favorites_api, created_favorite):
    response = favorites_api.delete_favorite_by_id(created_favorite["id"])
    assert response.status_code == 204
    assert response.text == ""
    assert favorites_api.get_favorite_by_id(created_favorite["id"]).status_code == 404


@allure.feature("Favorites")
@allure.title("DELETE /favorites/:id dengan id yang tidak ada")
def test_delete_unknown_favorite(favorites_api):
    response = favorites_api.delete_favorite_by_id(UNKNOWN_FAVORITE_ID)
    assert response.status_code == 404


@allure.feature("Favorites")
@allure.title("DELETE /favorites/:id tanpa token")
def test_delete_favorite_without_token(favorites_api_no_token, created_favorite):
    response = favorites_api_no_token.delete_favorite_by_id(created_favorite["id"])
    assert response.status_code == 401
