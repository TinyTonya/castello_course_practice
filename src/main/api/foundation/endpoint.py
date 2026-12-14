from dataclasses import dataclass
from enum import Enum
from typing import Optional, Type

from src.main.api.models.account_transactions_response import AccountTransactionsResponse
from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_repay_response import CreditRepayResponse
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.credit_request_response import CreditRequestResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.transfer_request import TransferBetweenAccountsRequest
from src.main.api.models.transfer_response import TransferBetweenAccountsResponse


#нужно рассказать поподробнее, какой смысл тут прописывать dataclass, что будет если не будет этого декоратора
@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]

#создаем некий класс, который ДЛЯ ВСЕХ наших ручек будет хранить информацию о запросе, ответе и урле
class Endpoint(Enum): #почему и зачем enum? позволяет обращаться к полям,как к Value
    #Я карточка ручки. Сам запросов не шлю.
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url = "/admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_LOGIN_USER = EndpointConfiguration(
        request_model = LoginUserRequest,
        url = "/auth/token/login",
        response_model = LoginUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = "/admin/users",
        response_model = None
    )

    USER_CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/account/create",
        response_model = CreateAccountResponse
    )

    USER_DEPOSIT_ACCOUNT = EndpointConfiguration(
        request_model = DepositAccountRequest,
        url="/account/deposit",
        response_model = DepositAccountResponse
    )

    USER_TRANSACTIONS_HISTORY = EndpointConfiguration(
        request_model= None,
        url = "/account/transactions",
        response_model=AccountTransactionsResponse
    )

    USER_TRANSFER_ACCOUNT = EndpointConfiguration(
        request_model= TransferBetweenAccountsRequest,
        url='/account/transfer',
        response_model=TransferBetweenAccountsResponse
    )

    USER_CREDIT_REQUEST = EndpointConfiguration(
        request_model=CreditRequestRequest,
        url="/credit/request",
        response_model=CreditRequestResponse
    )

    USER_CREDIT_REPAY = EndpointConfiguration(
        request_model=CreditRepayRequest,
        url="/credit/repay",
        response_model=CreditRepayResponse
    )

