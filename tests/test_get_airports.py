import allure


@allure.feature("Airports")
@allure.title("GET /airports mengembalikan 30 bandara halaman pertama")
def test_get_airports(airports_api):
    response = airports_api.get_airports()
    assert response.status_code == 200
    body = response.json()
    assert len(body["data"]) == 30
    assert all(item["type"] == "airport" for item in body["data"])
    assert {"first", "self", "last", "prev", "next"} <= body["links"].keys()


@allure.feature("Airports")
@allure.title("GET /airports halaman 2 berisi bandara yang berbeda")
def test_get_airports_second_page(airports_api):
    first_ids = {item["id"] for item in airports_api.get_airports().json()["data"]}
    response = airports_api.get_airports(page=2)
    assert response.status_code == 200
    second_ids = {item["id"] for item in response.json()["data"]}
    assert second_ids and first_ids.isdisjoint(second_ids)


@allure.feature("Airports")
@allure.title("GET /airports halaman melebihi jumlah halaman mengembalikan data kosong")
def test_get_airports_page_out_of_range(airports_api):
    response = airports_api.get_airports(page=99999)
    assert response.status_code == 200
    assert response.json()["data"] == []


@allure.feature("Airports")
@allure.title("GET /airports dengan nomor halaman tidak valid")
def test_get_airports_invalid_page(airports_api):
    response = airports_api.get_airports(page="abc")
    assert response.status_code == 404
