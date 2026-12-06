import allure


@allure.feature("Favorites")
@allure.title("DELETE /favorites/clear_all mengosongkan semua favorite")
def test_clear_all_favorites(favorites_api, created_favorite):
    response = favorites_api.clear_all()
    assert response.status_code == 204
    assert favorites_api.get_favorites().json()["data"] == []


@allure.feature("Favorites")
@allure.title("DELETE /favorites/clear_all tanpa token")
def test_clear_all_favorites_without_token(favorites_api_no_token):
    response = favorites_api_no_token.clear_all()
    assert response.status_code == 401


@allure.feature("Favorites")
@allure.title("DELETE /favorites/clear_all dengan token tidak valid")
def test_clear_all_favorites_invalid_token(favorites_api_invalid_token):
    response = favorites_api_invalid_token.clear_all()
    assert response.status_code == 401
