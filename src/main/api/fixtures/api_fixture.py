#для инициализации нашего апи-менеджера
import pytest

from src.main.api.classes.api_manager import ApiManager


@pytest.fixture #2. фикстура - это "окно выдачи". что написано в return, то тест от фикстуры и получит в переменную апи_менеджер
def api_manager(created_obj): #"мне нужна корзина"
    return ApiManager(created_obj) #собери менеджера, отдай ему корзину и верни менеджера с корзиной
