import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb
from src.main.api.models.credit_repay_request import CreditRepayRequest

@allure.feature("Погашение кредита")
@pytest.mark.api
class TestRepayCredit:
    @allure.title("Погашение кредита")
    def test_repay_credit_valid(self,db_session:Session, api_manager:ApiManager, create_credit_user_request, credit_request):
        with allure.step("Подготовка: создание счета, отправка запроса на кредит"):
            # Arrange: создали кредит
            credit = credit_request() # фабрика: создала счёт, запросила кредит, вернула ответ

        with allure.step("Действие: погашение кредита"):
            # Act: бизнес-шаг - гасим кредит
            repay_request = CreditRepayRequest(
                creditId=credit.credit_id,
                accountId=credit.account_id,
                amount=credit.amount,
            )
            response = api_manager.user_steps.credit_repay(create_credit_user_request, repay_request)

        with allure.step("API Проверка: сумма погашения равна сумме кредита"):
            # Assert
            assert response.amount_deposited == credit.amount

        with allure.step("DB Проверка: В таблице credit сумма погашения равна ожидаемой сумме"):
            credit_from_db = CreditCrudDb.get_credit_by_account_id(db_session, credit.account_id)
            assert credit_from_db.balance == 0, "В таблице credit баланс кредита не обнулился"

    @allure.title("Негативная проверка. Повторное погашение кредита")
    def test_repay_credit_not_valid(self,db_session:Session, api_manager: ApiManager, create_credit_user_request, credit_for_double_repay):
        with allure.step("Подготовка: создание счета с достаточным балансом для двойного погашения кредита, отправка запроса на кредит"):
            account, credit, deposit_amount = credit_for_double_repay

        with allure.step("ДЕйствие: первое погашение"):
            #первое погашение
            repay = CreditRepayRequest(creditId=credit.credit_id, accountId=credit.account_id, amount=credit.amount)
            api_manager.user_steps.credit_repay(create_credit_user_request, repay)

        with allure.step("Действие: повторное погашение"):
            #второе погашение
            response2 = api_manager.user_steps.credit_repay_unexpected(create_credit_user_request, repay)

        with allure.step("API Проверка: текст ошибки о том, что кредит уже был погашен"):
            assert response2.json().get("error") == "The credit has already been repaid"

        with allure.step("DB Проверка: В таблице credit сумма кредита равна нулю"):
            credit_from_db = CreditCrudDb.get_credit_by_account_id(db_session, credit.account_id)
            assert credit_from_db.balance == 0, "В таблице credit баланс кредита корректно равен нулю, доп.баланс не начислен"