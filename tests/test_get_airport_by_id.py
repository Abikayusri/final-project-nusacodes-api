import allure
import pytest

from data.airport_data import AIRPORT_DATA, EXPECTED_AIRPORT


@allure.feature("Airports")
@allure.title("GET /airports/:id dengan kode IATA valid")
def test_get_airport_by_id(airports_api):
    response = airports_api.get_airport_by_id(AIRPORT_DATA["valid_id"])
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["id"] == EXPECTED_AIRPORT["id"]
    assert data["type"] == "airport"
    for key in ("name", "city", "country", "iata", "icao"):
        assert data["attributes"][key] == EXPECTED_AIRPORT[key]


@allure.feature("Airports")
@allure.title("GET /airports/:id dengan kode tidak valid: {case}")
@pytest.mark.parametrize("case", ["unknown_id", "lowercase_id"])
def test_get_airport_by_invalid_id(airports_api, case):
    response = airports_api.get_airport_by_id(AIRPORT_DATA[case])
    assert response.status_code == 404
    assert response.json()["errors"][0]["status"] == "404"
