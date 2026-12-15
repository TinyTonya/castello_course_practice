import requests

from src.main.api.configs.config import Config
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse


class RequestSpecs:
    @staticmethod
    def base_headers():
        return {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    @staticmethod
    def admin_auth_headers():
        return RequestSpecs.auth_headers(
            username=Config.fetch("adminUsername"),
            password=Config.fetch("adminPassword")
        )

    @staticmethod
    #универсальный метод, который принимает логин и пароль, логинится, вытаскивает токен из ответа и
    # прокидывает его в хэдеры
    #Логинюсь сам: POST /api/auth/token/login с LoginUserRequest.
    # Получил 200 → разобрал LoginUserResponse(**response.json()) → достал token.
    # Собираю {"headers": {Content-Type, Accept, Authorization: Bearer *** "base_url": Config.fetch("backendUrl")}.
    # Если логин не 200 — бросаю Exception("Ошибка логина")
    def auth_headers(username: str, password: str):
        request = LoginUserRequest(username=username, password=password)
        response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=request.model_dump(),
            headers=RequestSpecs.base_headers(),
        )
        if response.status_code == 200:
            response_data=LoginUserResponse(**response.json()) #не понимаю эту строку. надо объяснить
            token = response_data.token
            headers = RequestSpecs.base_headers()
            headers["Authorization"] = f"Bearer {token}"
            return headers
        raise Exception("Ошибка логина")

    @staticmethod
    def unauthorized_headers():
        return RequestSpecs.base_headers()
