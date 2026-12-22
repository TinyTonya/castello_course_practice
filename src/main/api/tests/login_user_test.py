import allure
import pytest

from src.main.api.configs.config import Config
from src.main.api.models.login_user_request import LoginUserRequest

ADMIN_USERNAME = Config.fetch("adminUsername")
ADMIN_PASSWORD = Config.fetch("adminPassword")

@allure.feature("Логин пользователя")
@pytest.mark.api
class TestUserLogin:
    @allure.title("Проверка логина админом")
    def test_admin_login(self, api_manager):
        login_user_request= LoginUserRequest(username=ADMIN_USERNAME, password=ADMIN_PASSWORD) # передача тестовых данных через pydantic модель

        with allure.step("Действие: логинимся под кредами админа"):
            response = api_manager.admin_steps.login_user(login_user_request)
        with allure.step("Проверка: имя пользователя и роль соответствуют данным админа"):
            assert login_user_request.username == response.user.username
            assert response.user.role == "ROLE_ADMIN"

    @allure.title("Проверка логина юзером")
    def test_user_login(self,api_manager, create_user_request): #фикстура = "дано"
        with allure.step("Действие: логинимся под кредами юзера"):
            response = api_manager.admin_steps.login_user(create_user_request) #"когда login_user"
        with allure.step("Проверка: имя пользователя и роль соответствуют данным юзера"):
            assert create_user_request.username == response.user.username #"тогда проверки"
            assert response.user.role == "ROLE_USER"