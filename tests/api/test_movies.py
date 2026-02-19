import pytest
from utils.data_generator import DataGenerator


class TestMovies:
    """Тесты для работы с фильмами"""

    # ---------- Позитивные тесты ----------
    def test_create_movie_full(self, movie_api, clean_movie):
        """Создание фильма со всеми полями"""
        movie_data = DataGenerator.generate_movie_data()
        response = movie_api.create_movie(movie_data, expected_status=201)
        created = response.json()
        clean_movie.append(created["id"])

        for key in movie_data:
            assert created[key] == movie_data[key]

    def test_create_movie_minimal(self, movie_api, clean_movie):
        """Создание фильма с минимальными полями"""
        movie_data = {
            "name": DataGenerator.generate_movie_name(),
            "description": DataGenerator.generate_description(),
            "price": DataGenerator.generate_price(),
            "location": DataGenerator.generate_location(),
            "published": True,
            "genreId": DataGenerator.generate_genre_id()
        }
        response = movie_api.create_movie(movie_data, expected_status=201)
        created = response.json()
        clean_movie.append(created["id"])

        assert created["name"] == movie_data["name"]
        assert created["price"] == movie_data["price"]
        assert created["location"] == movie_data["location"]
        assert created["genreId"] == movie_data["genreId"]
        assert created["published"] is not None
        assert created["description"] is not None

    def test_get_movie_by_id(self, movie_api, clean_movie):
        """Получение фильма по ID"""
        movie_data = DataGenerator.generate_movie_data()
        create_resp = movie_api.create_movie(movie_data, expected_status=201)
        movie_id = create_resp.json()["id"]
        clean_movie.append(movie_id)

        get_resp = movie_api.get_movie(movie_id, expected_status=200)
        fetched = get_resp.json()
        assert fetched["id"] == movie_id
        assert fetched["name"] == movie_data["name"]

    def test_update_movie(self, movie_api, clean_movie):
        """Обновление фильма"""
        movie_data = DataGenerator.generate_movie_data()
        create_resp = movie_api.create_movie(movie_data, expected_status=201)
        movie_id = create_resp.json()["id"]
        clean_movie.append(movie_id)

        update_data = {
            "name": "Обновлённое название",
            "price": 999,
            "location": "MSK",
            "published": False
        }
        update_resp = movie_api.update_movie(movie_id, update_data, expected_status=200)
        updated = update_resp.json()

        assert updated["name"] == update_data["name"]
        assert updated["price"] == update_data["price"]
        assert updated["location"] == update_data["location"]
        assert updated["published"] == update_data["published"]
        assert updated["description"] == movie_data["description"]

    def test_delete_movie(self, movie_api):
        """Удаление фильма"""
        movie_data = DataGenerator.generate_movie_data()
        create_resp = movie_api.create_movie(movie_data, expected_status=201)
        movie_id = create_resp.json()["id"]

        movie_api.delete_movie(movie_id, expected_status=200)
        movie_api.get_movie(movie_id, expected_status=404)

    # ---------- Негативные тесты ----------
    def test_create_movie_duplicate_name(self, movie_api, clean_movie):
        """Нельзя создать фильм с уже существующим названием"""
        movie_name = DataGenerator.generate_unique_movie_name()
        movie_data = DataGenerator.generate_movie_data(name=movie_name)

        resp1 = movie_api.create_movie(movie_data, expected_status=201)
        movie_id = resp1.json()["id"]
        clean_movie.append(movie_id)

        movie_api.create_movie(movie_data, expected_status=409)


    def test_create_movie_invalid_genre(self, movie_api):
        """Ошибка при несуществующем genreId"""
        movie_data = DataGenerator.generate_movie_data(genreId=999)
        movie_api.create_movie(movie_data, expected_status=400)

    def test_update_nonexistent_movie(self, movie_api):
        """Обновление несуществующего фильма"""
        fake_id = 999999
        update_data = {"name": "Новое имя"}
        movie_api.update_movie(fake_id, update_data, expected_status=404)

    def test_delete_nonexistent_movie(self, movie_api):
        """Удаление несуществующего фильма"""
        fake_id = 999999
        movie_api.delete_movie(fake_id, expected_status=404)