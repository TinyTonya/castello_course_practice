import random

import allure
import pytest

from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.generators.random_amount import random_credit_amount
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.credit_request_response import CreditRequestResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
@allure.title("Создание юзера без прав на кредит")
def create_user_request(api_manager):#должна будет формировать запрос на создание пользователя, полчать пользователя и отдавать данные
    with allure.step("Генерация данных юзера"):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_USER"
    with allure.step("Создание юзера"):
        api_manager.admin_steps.create_user(user_request)
        return user_request

@pytest.fixture
@allure.title("Создание юзера с правами на кредит")
def create_credit_user_request(api_manager):
    with allure.step("Генерация данных тестового юзера юзера с правами на кредиты и его создание"):
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = "ROLE_CREDIT_SECRET"
        api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
@allure.title("Создание счета")
def user_account(api_manager, create_user_request):
    with allure.step("Создание счета"):
        account = api_manager.user_steps.create_account(create_user_request)
    return account

@pytest.fixture
@allure.title("Создание счета для юзера с ролью для кредитов")
def credit_role_user_account(api_manager, create_credit_user_request):
    with allure.step("Создание счета"):
        account = api_manager.user_steps.create_account(create_credit_user_request)
    return account


@pytest.fixture
@allure.title("Пополнение счета")
def deposit_account(api_manager, create_user_request):
    def _make(amount) -> DepositAccountRequest: #это замыкание. оно видит api_manager и create_user_request из внешней области
        #фабрика должна создать счет, пополнить его на amount, вернуть id и balance после пополнения.
        #фабрика не должна создавать фиксированное число объектов, "зашивать" суммы внутри себя, чистить после себя
        with allure.step("Создание счета"):
            account = api_manager.user_steps.create_account(create_user_request)
        with allure.step("Пополнение счета"):
            deposit = api_manager.user_steps.deposit_account(
                create_user_request,
                DepositAccountRequest(accountId=account.id, amount=amount),
            )
            return deposit
    return _make #отдаем функцию, не вызывая

@pytest.fixture
@allure.title("Запрос на кредит")
def credit_request(api_manager, create_credit_user_request):
    def _make() -> CreditRequestResponse:
        with allure.step("Создание счета"):
            account = api_manager.user_steps.create_account(create_credit_user_request)
        with allure.step("Генерация суммы кредита"):
            amount = random_credit_amount()
        with allure.step("Запрос на кредит"):
            credit = api_manager.user_steps.credit_request(
                create_credit_user_request,
                CreditRequestRequest(accountId=account.id, amount=amount, termMonths=12),
                )
            return credit
    return _make

@pytest.fixture
@allure.title("Запрос на кредит для дублирования погашения")
def credit_for_double_repay(api_manager, create_credit_user_request):
    #создаем счет
    account = api_manager.user_steps.create_account(create_credit_user_request)
    #определяем сумму депозита, достаточную для двойного погашения кредита
    deposit_amount = round(random.uniform(5000,9000), 2)
    api_manager.user_steps.deposit_account(
        create_credit_user_request,
        DepositAccountRequest(accountId=account.id, amount=deposit_amount),
    )
    #определяем сумму кредита от 5000 до deposit_amount
    credit_amount = round(random.uniform(5000,deposit_amount), 2)
    credit = api_manager.user_steps.credit_request(
        create_credit_user_request,
        CreditRequestRequest(accountId=account.id, amount=credit_amount, termMonths=12),
    )
    #возвращаем счет , кредит и первоначальную сумму на счете
    return account, credit, deposit_amount