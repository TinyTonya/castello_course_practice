import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb
from src.main.api.generators.random_amount import random_credit_amount
from src.main.api.models.credit_request_request import CreditRequestRequest

@allure.feature("Отправка запроса на кредит")
@pytest.mark.api
class TestCreditRequest:
    @allure.title("Запрос на кредит")
    def test_credit_request_valid_role(self,db_session:Session,  api_manager:ApiManager, create_credit_user_request): #передаем фикстуру с валидной ролью ROLE_CREDIT_SECRET
        with allure.step("Подготовка: создание счета, генерация суммы кредита"):
            account = api_manager.user_steps.create_account(create_credit_user_request)
            amount = random_credit_amount()

        with allure.step("Действие: запрос на кредит"):
            credit_request = CreditRequestRequest(accountId=account.id, amount=amount, termMonths=12)
            response = api_manager.user_steps.credit_request(create_credit_user_request, credit_request)

        with allure.step("API Проверка: в теле ответа id счета и сумма кредита соответствуют ожидаемым"):
            assert response.account_id == account.id
            assert response.amount == amount

        with allure.step("DB Проверка: в таблице credit id счета и сумма кредита соответствуют ожидаемым"):
            credit_from_db=CreditCrudDb.get_credit_by_account_id(db_session, account.id)
            assert credit_from_db.account_id == account.id, "ID счета в БД для выданного кредита не соответствует ожидаемому"
            assert credit_from_db.amount == amount, "Сумма кредита в БД не соответствует ожидаемой"


    @pytest.mark.xfail(reason="ответ API для 403 credit/request не соответствует спеке")
    @allure.title("Запрос кредита пользователем без прав")
    def test_credit_request_not_valid_role(self, db_session:Session, api_manager: ApiManager, create_user_request): #передаем фикстуру с невалидной ролью ROLE_USER
        with allure.step("Подготовка: создание счета, генерация суммы кредита"):
            account = api_manager.user_steps.create_account(create_user_request)
            amount = random_credit_amount()
            credit_request = CreditRequestRequest(accountId=account.id, amount=amount, termMonths=12)

        with allure.step("Действие: отправка невалидного запроса на кредит"):
            response = api_manager.user_steps.credit_request_unexpected(create_user_request, credit_request)

        with allure.step("Проверка: в теле ответа присутствует поле error"):
            assert response.json().get("error") is not None

        with allure.step("DB Проверка: в таблице credit нет id счета"):
            credit_from_db=CreditCrudDb.get_credit_by_account_id(db_session, account.id)
            assert credit_from_db is None, "ID счета  для невалидной операции отображается в БД"