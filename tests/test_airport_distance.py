import allure
import pytest

from data.airport_data import DISTANCE_DATA


@allure.feature("Airports")
@allure.title("POST /airports/distance dengan dua kode bandara valid")
def test_airport_distance(airports_api):
    data = DISTANCE_DATA["valid"]
    response = airports_api.get_distance(data)
    assert response.status_code == 200
    body = response.json()["data"]
    assert body["id"] == f"{data['from']}-{data['to']}"
    assert body["type"] == "airport_distance"
    attributes = body["attributes"]
    assert attributes["from_airport"]["iata"] == data["from"]
    assert attributes["to_airport"]["iata"] == data["to"]
    assert attributes["kilometers"] > 0
    assert attributes["miles"] < attributes["kilometers"]


@allure.feature("Airports")
@allure.title("POST /airports/distance dengan data tidak valid: {case}")
@pytest.mark.parametrize("case", ["missing_to", "invalid_codes"])
def test_airport_distance_invalid(airports_api, case):
    response = airports_api.get_distance(DISTANCE_DATA[case])
    assert response.status_code == 422
    assert response.json()["errors"][0]["status"] == "422"
