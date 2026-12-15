import allure
import pytest

from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.db.models.account_table import Account


@allure.feature("Создание счета")
@pytest.mark.api
class TestCreateAccount:
    @allure.title("Позитивный сценарий. Создание счета")
    def test_create_account(self, db_session, api_manager, create_user_request):
        with allure.step("Действие: создание нового счета"):
            response = api_manager.user_steps.create_account(create_user_request)
        with allure.step("API Проверка: Баланс нового счета равен нулю"):
            assert response.balance == 0
        with allure.step("ДЕйствие: запрос в БД к таблице account"):
            account_from_db = AccountCrudDb.get_account_by_id(db_session, response.id)
        with allure.step("DB Проверка: наличие счета с указанным id в таблице Account"):
            assert account_from_db.id == response.id, "Счет не создан, id счета нет в БД"
        with allure.step("DB Проверка: у счета не пустой баланс в таблице Account"):
            assert account_from_db.balance is not None, "Баланс в БД пустой"




