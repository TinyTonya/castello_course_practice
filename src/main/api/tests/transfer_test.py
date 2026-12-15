import allure
import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.generators.random_amount import random_transfer_amount_and_initial_deposit, random_deposit_amount
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferBetweenAccountsRequest

@allure.feature("Перевод между счетами")
@pytest.mark.api
class TestTransferBetweenAccounts:
    @allure.title("Перевод между счетами")
    def test_transfer_positive(self, db_session:Session, api_manager: ApiManager, create_user_request: CreateUserRequest, deposit_account): #deposit_account - фикструра на пополнение счета
        with allure.step("Подготовка тестовых данных: суммы для пополнения счетов"):
            transfer_amount1, source_balance1 = random_transfer_amount_and_initial_deposit()
            source_balance2 = random_deposit_amount()
            account1 = deposit_account(source_balance1)
            account2 = deposit_account(source_balance2)
        with allure.step("Подготовка: создание и пополнение 2х счетов"):
            transfer_request = TransferBetweenAccountsRequest(
                fromAccountId=account1.id,
                toAccountId=account2.id,
                amount=transfer_amount1,
            )
        with allure.step("Действие: запрос перевода с валидной суммой"):
            response = api_manager.user_steps.transfer_between_accounts(create_user_request, transfer_request)
        with allure.step("Проверка: id счетов соответствуют ранее созданным"):
            assert response.from_account_id == account1.id
            assert response.to_account_id == account2.id
        with allure.step("API Проверка: логика вычисления баланса from_account_id_balance"):
            assert response.from_account_id_balance == pytest.approx(source_balance1 - transfer_amount1)
        with allure.step("API Проверка: доп.проверка балансов счетов через историю транзакций"):
            assert api_manager.user_steps.get_account_transactions(create_user_request, account1.id).balance == pytest.approx(source_balance1 - transfer_amount1) #pytest.approx для действия с float - примерно равно с погрешностью на десятитысячные после запятой
            assert api_manager.user_steps.get_account_transactions(create_user_request, account2.id).balance == pytest.approx(source_balance2 + transfer_amount1)

        with allure.step("DB Проверка: в таблице Account баланс обоих счетов соответствует ожидаемому"):
            account1_from_db = AccountCrudDb.get_account_by_id(db_session, account1.id)
            assert account1_from_db.balance == pytest.approx(source_balance1 - transfer_amount1), "Баланс счета 'от кого' не соответствует ожидаемому"
            account2_from_db = AccountCrudDb.get_account_by_id(db_session, account2.id)
            assert account2_from_db.balance == pytest.approx(source_balance2 + transfer_amount1), "Баланс счета 'кому' не соответствует ожидаемому"


    @pytest.mark.parametrize("amount", [499.99, 10000.01, 0, -1])
    @allure.title("Негативные проверки. Перевод на сумму {amount} вне лимитов")
    def test_transfer_negative(self,db_session:Session, api_manager:ApiManager, create_user_request: CreateUserRequest, deposit_account, amount):
        with allure.step("Подготовка тестовых данных: суммы для пополнения счетов"):
            source_balance1 = random_deposit_amount()
            source_balance2 = random_deposit_amount()
            from_account = deposit_account(source_balance1)
            to_account = deposit_account(source_balance2)

        with allure.step("Подготовка: создание и пополнение 2х счетов"):
            transfer_request = TransferBetweenAccountsRequest(
                fromAccountId=from_account.id,
                toAccountId=to_account.id,
                amount= amount,
            )

        with allure.step("Действие: запрос перевода с невалидной суммой"):
            api_manager.user_steps.transfer_between_accounts_unexpected(create_user_request, transfer_request)

        #проверяем балансы обоих счетов через историю транзакций
        with allure.step("Проверка: оба баланса остались без изменений"):
            assert api_manager.user_steps.get_account_transactions(create_user_request, transfer_request.from_account_id).balance == source_balance1
            assert api_manager.user_steps.get_account_transactions(create_user_request, transfer_request.to_account_id).balance == source_balance2

        with allure.step("DB Проверка: в таблице Account баланс обоих счетов соответствует ожидаемому"):
            account1_from_db = AccountCrudDb.get_account_by_id(db_session, from_account.id)
            assert account1_from_db.balance == source_balance1, "Баланс счета 'от кого' не соответствует ожидаемому"
            account2_from_db = AccountCrudDb.get_account_by_id(db_session, to_account.id)
            assert account2_from_db.balance == source_balance2, "Баланс счета 'кому' не соответствует ожидаемому"

