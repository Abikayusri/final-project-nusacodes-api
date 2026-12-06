import pytest

from api.airports_api import AirportsApi
from api.favorites_api import FavoritesApi
from api.tokens_api import TokensApi
from data.favorite_data import FAVORITE_DATA
from data.token_data import INVALID_TOKEN
from utils.config import AG_TOKEN


@pytest.fixture
def airports_api():
    return AirportsApi()


@pytest.fixture
def tokens_api():
    return TokensApi()


@pytest.fixture
def favorites_api():
    return FavoritesApi(AG_TOKEN)


@pytest.fixture
def favorites_api_no_token():
    return FavoritesApi()


@pytest.fixture
def favorites_api_invalid_token():
    return FavoritesApi(INVALID_TOKEN)


@pytest.fixture
def created_favorite(favorites_api):
    response = favorites_api.create_favorite(FAVORITE_DATA["valid"])
    assert response.status_code == 201
    favorite = response.json()["data"]
    yield favorite
    favorites_api.delete_favorite_by_id(favorite["id"])
