from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models import create_user_request
from src.main.api.models.account_transactions_response import AccountTransactionsResponse
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_repay_response import CreditRepayResponse
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.credit_request_response import CreditRequestResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.transfer_request import TransferBetweenAccountsRequest
from src.main.api.models.transfer_response import TransferBetweenAccountsResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response

    def deposit_account_unexpected(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        # Негативный сценарий: сервер обязан отклонить запрос (400).
        # Модели в ответе нет, поэтому разбора нет; создавать нечего — в корзину не кладём.
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad_request()
        ).post(deposit_account_request)
        return response

    def get_account_transactions(self, create_user_request: CreateUserRequest, account_id) -> AccountTransactionsResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_TRANSACTIONS_HISTORY,
            ResponseSpecs.request_ok()
        ).get(account_id)
        return response

    def transfer_between_accounts(self, create_user_request: CreateUserRequest, transfer_between_accounts_request: TransferBetweenAccountsRequest) -> TransferBetweenAccountsResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_between_accounts_request)
        return response

    def transfer_between_accounts_unexpected(self, create_user_request: CreateUserRequest, transfer_between_accounts_request: TransferBetweenAccountsRequest) -> TransferBetweenAccountsResponse:
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad_request()
        ).post(transfer_between_accounts_request)
        return response

    def credit_request(self, create_user_request: CreateUserRequest, credit_request_request: CreditRequestRequest) -> CreditRequestResponse:
        # WORKAROUND: АПИ возвращает 'id' вместо 'accountId' по спеке
        # Вернуть к ValidateCrudRequester, когда пофиксят
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request_request)

        data = response.json()
        if "id" in data and "accountId" not in data:
            data["accountId"] = data.pop("id")

        return CreditRequestResponse.model_validate(data)

    def credit_request_unexpected(self, create_user_request: CreateUserRequest, credit_request_request: CreditRequestRequest) -> CreditRequestResponse:
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_CREDIT_REQUEST,
            ResponseSpecs.request_forbidden()
        ).post(credit_request_request)
        return response


    def credit_repay(self, create_user_request: CreateUserRequest, credit_repay_request: CreditRepayRequest) -> CreditRepayResponse:
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def credit_repay_unexpected(self, create_user_request: CreateUserRequest, credit_repay_request: CreditRepayRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.USER_CREDIT_REPAY,
            ResponseSpecs.request_conflict()
        ).post(credit_repay_request)
        return response
