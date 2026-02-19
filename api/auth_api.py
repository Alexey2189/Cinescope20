from api.base_api import BaseAPI
from constants import AUTH_BASE_URL


class AuthAPI(BaseAPI):
    def __init__(self, session):
        super().__init__(session, base_url=AUTH_BASE_URL)
        self.endpoint = "/login"

    def login_user(self, email, password):
        login_data = {
            "email": email,
            "password": password
        }
        response = self.requester.send_request(
            method="POST",
            endpoint=self.endpoint,
            data=login_data,
            expected_status=200
        )
        return response

    def get_access_token(self, email, password):
        response = self.login_user(email, password)
        response_data = response.json()
        token = response_data.get('accessToken')
        return token