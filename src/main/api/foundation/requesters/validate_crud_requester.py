from typing import Optional

import allure

from src.main.api.configs.config import Config
from src.main.api.foundation.http_requester import HttpRequester
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.models.base_model import BaseModel

#единственная задача этого класса - превратить сырой requests.Response в объект модели, чтобы тест мог читать
# response.username вместо response.json()["username"]
# Если бы разбор в модель жил внутри CrudRequester(который проверяет статус и возвращает сырой респонс),
# любой негативный тест падал бы ValidationError вместо того,чтобы вернуть Response и дать  проверить тело ошибки.
# Поэтому классы разделены: «нужен объект» и «нужен сырой ответ» — это выбор вызывающего.
class ValidateCrudRequester(HttpRequester): #почему наследуемся от этого?? почему не просто от реквестера? - это наследие полумиграции. от реквестера потом избавимся
    #Мне дали три вещи. Поля я сохраню через super().__init__,
    # а ещё соберу внутри настоящий транспорт — CrudRequester с теми же тремя аргументами. Сам я отправлять не умею.
    def __init__(self, request_spec, endpoint, response_spec): #почему у каких-то реквестеров есть init, а у каких-то нет?? ОТВЕТ: CrudRequester своего __init__ не пишет → берёт родительский, ему добавить нечего. ValidateCrudRequester пишет свой, потому что ему нужно дополнительно положить в объект ещё один объект
        super().__init__(request_spec, endpoint, response_spec) # зачем эта строка??
        self.crud_requester = CrudRequester(
            request_spec = request_spec,
            endpoint = endpoint,
            response_spec = response_spec
        )

#отправлять запросы будем через круд-реквестер. Этот ValidateCrudRequester нужен только для того чтобы валидировать модели и отдавать модели наполненные нашими данными из респонса
    #Получил Response. Ещё раз прогнал spec (дубль, безвредно). Теперь главное: endpoint.value.response_model —
    # это класс CreateUserResponse — вызываю model_validate(response.json()).
    # Словарь стал объектом, поля и типы сверены. Возвращаю объект.
    def post(self, model: Optional[BaseModel] = None) -> BaseModel: #обертка над круд-веквестером чтобы валидировать ответ и распаковывать его
        response = self.crud_requester.post(model)
        with allure.step(f" POST {Config.fetch("backendUrl")}{self.endpoint.value.url} and Validated Model"):
            allure.attach(f"Validated Model response: {self.endpoint.value.response_model.__name__}")

        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json()) #жесть. ничего не понимаю

    def delete(self, user_id: int):
        response = self.crud_requester.delete(user_id)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())

    def get(self, account_id: int):
        response = self.crud_requester.get(account_id)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())