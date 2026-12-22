#для создания юзеров и очистки данных
import logging
from typing import List, Any

import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_response import CreateUserResponse


@pytest.fixture
def created_obj(): #каждый тест = новый вызов created_obj() = новый генератор = новый пустой список (потому что scope="function")
    objects: List[Any] = [] #создаю пустую корзину
    yield objects #отдаю корзину и замираю, вернусь, когда тест закончится. Pytest "разбудит", когда тест закончится
    clean_user(objects) #код после yield выполняется всегда — pytest доводит генератор до конца независимо от исхода теста.
    #Иду по корзине. Для каждого CreateUserResponse — ApiManager(objects).admin_steps.delete_user(obj.id).
    # Менеджер создаю заново, потому что того, что был в тесте, уже нет.

def clean_user(objects: List[Any]):
    api_manager = ApiManager(objects)
    for obj in objects:
        if isinstance(obj, CreateUserResponse): #является ли элемент объектом определенного класса? что это значит?
            #у нас есть модель CreateUserResponse, мы проверяем, что если объект в списке - это CreateUserResponse, то для него по id запустим удаление
            api_manager.admin_steps.delete_user(obj.id)
        else:
            logging.warning(f"Ошибка при удалении user_id: {obj.id}")