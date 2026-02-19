import pytest
import requests

from api.api_manager import ApiManager


@pytest.fixture(scope="session")
def api_manager():
    session = requests.Session()
    manager = ApiManager(session)

    token = manager.authorize_admin()

    assert token is not None, "Не удалось получить токен"

    return manager


@pytest.fixture
def movie_api(api_manager):
    """Фикстура для прямого доступа к MovieAPI (с уже авторизованной сессией)"""
    return api_manager.movie_api


@pytest.fixture
def auth_api(api_manager):
    """Фикстура для AuthAPI"""
    return api_manager.auth_api


@pytest.fixture(scope="function")
def clean_movie(movie_api):
    """
    Фикстура для очистки созданных фильмов после теста
    Возвращает список ID созданных фильмов, которые нужно удалить
    """
    created_movie_ids = []
    yield created_movie_ids

    for movie_id in created_movie_ids:
        try:
            movie_api.delete_movie(movie_id, expected_status=200)
            print(f"Фильм {movie_id} удалён")
        except Exception as e:
            print(f"Не удалось удалить фильм {movie_id}: {e}")


import traceback


@pytest.fixture(scope="session")
def api_manager():
    """
    Фикстура создает сессию, авторизует админа и возвращает ApiManager.
    """
    session = requests.Session()
    manager = ApiManager(session)

    try:
        print("Вызов manager.authorize_admin()...")
        token = manager.authorize_admin()
        print(f"✅ Токен получен: {token[:30] if token else 'None'}...")
        return manager
    except Exception as e:
        print("\n" + "❌" * 30)
        print("ОШИБКА В ФИКСТУРЕ api_manager:")
        print(f"Тип ошибки: {type(e).__name__}")
        print(f"Сообщение: {str(e)}")
        print("\nПолный traceback:")
        traceback.print_exc()
        print("❌" * 30 + "\n")
        raise