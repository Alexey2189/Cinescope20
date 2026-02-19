from api.auth_api import AuthAPI
from api.movie_api import MovieAPI
from constants import ADMIN_USERNAME, ADMIN_PASSWORD

class ApiManager:
    def __init__(self, session):
        self.session = session
        self.auth_api = AuthAPI(session)
        self.movie_api = MovieAPI(session)
        self._token = None

    def authorize_admin(self):
        try:
           response = self.auth_api.login_user(
                email=ADMIN_USERNAME,
                password=ADMIN_PASSWORD
            )

           response_data = response.json()

           self._token = response_data.get('accessToken')

           if not self._token:
               raise Exception(f"Токен не найден в ответе: {response_data}")

           self.movie_api._update_session_headers(Authorization=f"Bearer {self._token}")
           return self._token

        except Exception as e:
            print(f"\n❌ ОШИБКА ПРИ АВТОРИЗАЦИИ: {e}")
            import traceback
            traceback.print_exc()
            raise