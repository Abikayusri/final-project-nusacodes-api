import allure


@allure.feature("Favorites")
@allure.title("GET /favorites berisi favorite yang baru dibuat")
def test_get_favorites(favorites_api, created_favorite):
    response = favorites_api.get_favorites()
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()["data"]]
    assert created_favorite["id"] in ids


@allure.feature("Favorites")
@allure.title("GET /favorites tanpa token")
def test_get_favorites_without_token(favorites_api_no_token):
    response = favorites_api_no_token.get_favorites()
    assert response.status_code == 401


@allure.feature("Favorites")
@allure.title("GET /favorites dengan token tidak valid")
def test_get_favorites_invalid_token(favorites_api_invalid_token):
    response = favorites_api_invalid_token.get_favorites()
    assert response.status_code == 401
