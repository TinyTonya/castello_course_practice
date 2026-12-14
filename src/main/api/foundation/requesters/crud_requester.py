from typing import Optional

import allure
import requests
from requests import Response

from src.main.api.configs.config import Config
from src.main.api.foundation.http_requester import HttpRequester
from src.main.api.models.base_model import BaseModel


class CrudRequester(HttpRequester):
    def post(self, model: Optional[BaseModel]) -> Response:
        body = model.model_dump(by_alias=True) if model is not None else ""
        with allure.step(f"POST {Config.fetch("backendUrl")}{self.endpoint.value.url}"):
            allure.attach(
                str(body),
                "Request body",
                allure.attachment_type.JSON)

        response = requests.post(
            url = f"{Config.fetch("backendUrl")}{self.endpoint.value.url}",
            headers = self.request_spec,
            json = body
        )

        allure.attach(
            response.text,
            "Response body",
            allure.attachment_type.JSON
        )

        self.response_spec(response)
        return response

    def delete(self, user_id: int) -> Response: #удалять юезра по его айди, то есть функция delete должна принимать User_id
        response = requests.delete(
            url= f"{Config.fetch("backendUrl")}{self.endpoint.value.url}/{user_id}",#тут надо указать урл для удаления, для этого он должен быть указан в наших endpoint.py
            headers = self.request_spec,
        )
        self.response_spec(response)
        return response

    def get(self, account_id: int) -> Response: #функция должна принимать account_id для получения истории транзакций
        response = requests.get(
            url= f"{Config.fetch("backendUrl")}{self.endpoint.value.url}/{account_id}",#тут надо указать урл для гета, для этого он должен быть указан в наших endpoint.py
            headers = self.request_spec,
        )
        self.response_spec(response)
        return response