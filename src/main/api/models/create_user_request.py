from typing import Annotated

from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel

#генератор будетп роходиться по типам наших полей и смотреть на то,есль ли у него аннотация regex
class CreateUserRequest(BaseModel):
    username: Annotated[str, CreationRule(regex=r'^[A-Za-z0-9]{3,15}$')] #первый раз вижу как составляется регулярное выражение, надо объяснить.
    password: Annotated[str, CreationRule(regex=r'^[A-Z]{3}[a-z]{1}[0-9]{2}[!@#]{4}$')] #эта регулярка не соответствует ТЗ
    role: Annotated[str, CreationRule(regex=r'^ROLE_USER$')]
