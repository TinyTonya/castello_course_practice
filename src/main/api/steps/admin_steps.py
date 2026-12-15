from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps
from requests import Response



class AdminSteps(BaseSteps):#«Бизнес-действие "создай пользователя". Мне нужно три вещи, и я их собираю сам:
    # — кто мы → RequestSpecs.auth_headers("admin", "123456");
    # — какая ручка → Endpoint.ADMIN_CREATE_USER;
    # — что считаем успехом → ResponseSpecs.request_ok().
    # Отдаю всё это ValidateCrudRequester и говорю: .post
    def create_user(self, create_user_request: CreateUserRequest): #дай мне create_user_request. это будет модель
        response = ValidateCrudRequester( #какой реквестер создан: ValidateCrudRequester = модель + проверенная форма; CrudRequester = сырой Response, форма не проверена.
            RequestSpecs.admin_auth_headers(),  # вместо хардкода кредов. #этот шаг сам логинится под админом, сохраняет модель ответа ЛОГИНА, видимо валидирует модель ответа, проверяет статус-код
            Endpoint.ADMIN_CREATE_USER, #урл и модели для запроса и ответа CREATE_USER берем отсюда
            ResponseSpecs.request_ok() #Я не проверяю. Я выдаю инструкцию: функцию confirm(response),
            # внутри которой assert response.status_code == 200. Вызовешь — тогда и проверю. Пока просто отдаю функцию.
        ).post(create_user_request)
        #когда получили ответ от ValidateCrudRequester, положу его в корзину и верну его тесту
        self.created_obj.append(response) #созданный объект (тело ответа при создании юзера) записываем в корзину
        return response

    def create_user_unexpected(self, create_user_request: CreateUserRequest) -> Response:
        # Негативный сценарий: сервер обязан отклонить запрос (400).
        # Модели в ответе нет, поэтому разбора нет; создавать нечего — в корзину не кладём.
        response = CrudRequester(
            RequestSpecs.admin_auth_headers(),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_bad_request()
        ).post(create_user_request)
        return response

    def delete_user(self, user_id: int):
        CrudRequester(#не вызываем валидейт реквестер, потому что для удаления нам валидация не нужна
            RequestSpecs.admin_auth_headers(),
            Endpoint.ADMIN_DELETE_USER,
            ResponseSpecs.request_ok()
        ).delete(user_id)

    def login_user(self, login_user_request: LoginUserRequest) -> LoginUserResponse:
        response = ValidateCrudRequester(
            RequestSpecs.unauthorized_headers(),
            Endpoint.ADMIN_LOGIN_USER,
            ResponseSpecs.request_ok()
        ).post(login_user_request)
        return response
