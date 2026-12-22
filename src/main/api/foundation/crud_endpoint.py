from typing import Protocol, Optional

from requests import Response

from src.main.api.models.base_model import BaseModel


#протокол - описывает интерфейс для статической проверки типов без необходимости наследования. Если класс использует методы, то будет считаться совместимым с этим протоколом
class CrudEndpoint(Protocol):
    def post(self, model:Optional[BaseModel]) -> BaseModel | Response:...

    def get(self, user_id: int) -> BaseModel | Response:...

    def delete(self, user_id: int) -> BaseModel | Response:...
