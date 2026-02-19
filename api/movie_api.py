from api.base_api import BaseAPI
from constants import MOVIE_BASE_URL


class MovieAPI(BaseAPI):
    def __init__(self, session):
        super().__init__(session, base_url=MOVIE_BASE_URL)
        self.endpoint = "/movies"

    def create_movie(self, movie_data, expected_status=201):
        """Создание фильма"""

        return self.requester.send_request(
            method="POST",
            endpoint=self.endpoint,
            data=movie_data,
            expected_status=expected_status
        )

    def get_movie(self, movie_id, expected_status=200):
        """Получение фильма по ID"""
        url = f"{self.endpoint}/{movie_id}"

        return self.requester.send_request(
            method="GET",
            endpoint=url,
            expected_status=expected_status
        )

    def get_all_movies(self, params=None, expected_status=200):
        """Получение списка всех фильмов"""
        return self.requester.send_request(
            method="GET",
            endpoint=self.endpoint,
            params=params,
            expected_status=expected_status
        )

    def update_movie(self, movie_id, movie_data, expected_status=200):
        """Обновление фильма"""
        url = f"{self.endpoint}/{movie_id}"

        return self.requester.send_request(
            method="PATCH",
            endpoint=url,
            data=movie_data,
            expected_status=expected_status
        )

    def delete_movie(self, movie_id, expected_status=200):
        """Удаление фильма"""
        url = f"{self.endpoint}/{movie_id}"

        return self.requester.send_request(
            method="DELETE",
            endpoint=url,
            expected_status=expected_status
        )