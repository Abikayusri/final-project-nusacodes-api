from api.base_client import BaseClient
from utils.http_method import HttpMethod

class FavoritesApi(BaseClient):
    def get_favorites(self, page=None):
        params = {"page": page} if page else None
        return self.request(HttpMethod.GET, "/favorites", params=params)

    def get_favorite_by_id(self, favorite_id):
        return self.request(HttpMethod.GET, f"/favorites/{favorite_id}")

    def create_favorite(self, data):
        return self.request(HttpMethod.POST, "/favorites", data=data)

    def update_favorite(self, favorite_id, data):
        return self.request(HttpMethod.PATCH, f"/favorites/{favorite_id}", data=data)

    def delete_favorite_by_id(self, favorite_id):
        return self.request(HttpMethod.DELETE, f"/favorites/{favorite_id}")

    def clear_all(self):
        return self.request(HttpMethod.DELETE, "/favorites/clear_all")