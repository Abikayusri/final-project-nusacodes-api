from api.base_client import BaseClient
from utils.http_method import HttpMethod


class AirportsApi(BaseClient):
    def get_airports(self, page=None):
        params = {"page": page} if page else None
        return self.request(HttpMethod.GET, "/airports", params=params)

    def get_airport_by_id(self, airport_id):
        return self.request(HttpMethod.GET, f"/airports/{airport_id}")

    def get_distance(self, data):
        return self.request(HttpMethod.POST, "/airports/distance", data=data)
