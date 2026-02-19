from custom_requester import CustomRequester
from constants import AUTH_BASE_URL


class BaseAPI:
    def __init__(self, session, base_url=None):
        if base_url is None:
            self.base_url = AUTH_BASE_URL,
        else:
            self.base_url = base_url

        self.requester = CustomRequester(
            session=session,
            base_url=self.base_url
        )

    def _update_session_headers(self, **kwargs):
        if hasattr(self, 'requester'):
            self.requester._update_session_headers(**kwargs)