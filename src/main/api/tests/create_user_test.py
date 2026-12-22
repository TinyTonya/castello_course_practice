import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.user_crud import UserCrudDb


@allure.feature("Создание пользователя")
@pytest.mark.api
class TestCreateUser:
    @allure.title("Создание нового юзера")
    def test_create_user_valid(self, api_manager: ApiManager, db_session:Session):
        with allure.step("Генерация тестовых данных"):
            create_user_request = RandomModelGenerator.generate(CreateUserRequest)

        with allure.step("Действие: создание пользователя"):
            response = api_manager.admin_steps.create_user(create_user_request)

        with allure.step("API Проверка: имя и роль пользователя соответствуют данным из запроса"):
            assert create_user_request.username == response.username
            assert create_user_request.role == response.role
        #добавляем интеграционный тест - что в БД появился такой юзер. передаем в тест еще одну фикстуру - db_session
        with allure.step("Запрос в БД: поиск записи по username"):
            user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        with allure.step("DB Проверка: в БД в таблице User есть созданный пользователь"):
            assert user_from_db.username == create_user_request.username, "Созданного пользователя нет в БД"


    @pytest.mark.parametrize(
        "username, password",
        [
            ("Нелатиница", "Passw0rd!"), #логин не латиница
            ("ab", "Passw0rd!"),
            ("MoreThan15SymbolsName", "Passw0rd!"),
            ("specSymbols@", "Passw0rd!"),
            ("ValidName1", "Sh0rt!"), # пароль короткий
            ("ValidName2", "Нелатиница"), #пароль не латиница
            ("ValidName3", "p@ssw0rd"), #пароль без большой буквы
            ("ValidName4", "P@SSW0RD"),  # пароль без маленькой буквы
            ("ValidName5", "P@ssword"),  # пароль без цифры
            ("ValidName6", "Passw0rd"), # пароль без спецсимвола
        ]
    )
    @allure.title("Негативные проверки. Создание юзера с невалидным username/password")
    def test_create_user_invalid(self, db_session: Session, api_manager: ApiManager, username: str, password: str):
        with allure.step("Действие: создание пользователя"):
            create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")

        with allure.step("Проверка: Bad Request для невалидного запроса"):
            api_manager.admin_steps.create_user_unexpected(create_user_request)
        with allure.step("Запрос в БД: поиск записи по username"):
            user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        with allure.step("DB Проверка: в БД в таблице User нет ни одного из пользователей"):
            assert user_from_db is None, "Пользователь создан, ошибка"