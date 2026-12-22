from typing import Dict, Callable

from src.main.api.foundation.endpoint import Endpoint


#ничего не наследует. будет получать реквест-спеку, эндпоинт и респонс-спеку
class HttpRequester:
    def __init__(self, request_spec: Dict, endpoint: Endpoint, response_spec: Callable):
        self.request_spec = request_spec
        self.endpoint = endpoint
        self.response_spec = response_spec
