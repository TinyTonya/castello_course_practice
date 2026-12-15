import random

import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.models.deposit_account_request import DepositAccountRequest

@allure.feature("Пополнение счета")
@pytest.mark.api
class TestDepositAccount:
    @pytest.mark.parametrize("amount", [round(random.uniform(1000, 9000), 2)])
    @allure.title("Пополнение счета")
    def test_deposit_account_positive(self, db_session:Session, api_manager: ApiManager, create_user_request, user_account, amount): #user_account - фикстура, которая сама тоже обращается к другой фикстуре create_user_request - таким образом цепочка фикстур создает рандом юзера и счет для него
        with allure.step("DB Проверка: в таблице Account баланс счета до отправки запроса на перевод равен нулю "):
            account_from_db = AccountCrudDb.get_account_by_id(db_session, user_account.id)
            assert account_from_db.balance == 0

        with allure.step("Подготовка: собираем id счета и сумму пополнения"):
            deposit = DepositAccountRequest(accountId=user_account.id, amount=amount) #собираем тело запроса

        with allure.step("ДЕйствие:: отправка запроса на пополнение счета"):
            response = api_manager.user_steps.deposit_account(create_user_request, deposit) #передаем собранное тело запроса

        with allure.step("API Проверка: id счета и баланс счета соответствуют ожидаемым"):
            assert response.id == user_account.id
            assert response.balance == amount

        with allure.step("DB Проверка: id счета и баланс счета в БД соответствуют ожидаемым"):
            db_session.refresh(account_from_db)  # ← принудительно перечитать из БД
            assert account_from_db.id == user_account.id
            assert account_from_db.balance == amount, "Баланс счета в БД не соответствует сумме пополнения"


    @allure.title("Негативные проверки. Пополнение на сумму {amount} вне лимитов")
    @pytest.mark.parametrize("amount", [0.5, 999.99, 9000.01, 10 ** 9])

    def test_deposit_account_negative(self, db_session:Session, api_manager:ApiManager, create_user_request, user_account, amount):
        with allure.step("DB Проверка: в таблице Account баланс счета до отправки запроса на перевод равен нулю "):
            account_from_db = AccountCrudDb.get_account_by_id(db_session, user_account.id)
            assert account_from_db.balance == 0
        with allure.step("API Проверка: перед стартом теста баланс счета равен нулю"):
            assert user_account.balance == 0

        with allure.step("Подготовка: собираем id счета и сумму пополнения"):
            deposit = DepositAccountRequest(accountId=user_account.id, amount=amount)

        with allure.step("Действие:: отправка невалидного запроса на пополнение счета (сумма пополнения вне лимитов)"):
            response = api_manager.user_steps.deposit_account_unexpected(create_user_request, deposit)

        with allure.step("Проверка: API вернул текст ошибки с информацией о лимитах"):
            assert "between 1000 and 9000" in response.json()["error"]

        with allure.step("Действие: отправка запроса к истории транзакций по счету"):
            # раз предыдущая ручка вернула 400-ку без инфы о балансе, надо проверить текущий баланс через историю транзакций счета
            history = api_manager.user_steps.get_account_transactions(create_user_request, user_account.id)

        with allure.step("API Проверка: баланс счета равен нулю и транзакции по счету отсутствуют"):
            assert history.balance == 0
            assert history.transactions == []

        with allure.step("DB Проверка: в таблице Account баланс счета равен нулю"):
            account_from_db = AccountCrudDb.get_account_by_id(db_session, user_account.id)
            assert account_from_db.balance == 0







