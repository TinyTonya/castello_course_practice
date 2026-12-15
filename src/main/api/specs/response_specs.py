from http import HTTPStatus
from requests import Response

# ResponseSpecs — это фабрика проверок.
# Каждый метод (request_ok, request_created...) создаёт функцию-проверку,
# но НЕ выполняет её сразу. Проверка случится позже, внутри requester.post().
#
# Зачем такая сложность:
#   Requester не знает заранее, какой статус ожидать (200 или 400).
#   Тест знает. Поэтому тест говорит requester'у:
#   "Вот тебе готовая инструкция — примени её, когда получишь ответ".
#   Инструкция = функция confirm, которую мы возвращаем как объект.
#
# Цепочка:
#   1. В тесте: response_spec = ResponseSpecs.request_ok()
#      → создаётся функция confirm, assert пока НЕ срабатывает
#   2. В Requester: self.response_spec = response_spec
#      → функция просто сохраняется
#   3. В requester.post(): после HTTP-запроса вызываем self.response_spec(response)
#      → ТОЛЬКО СЕЙЧАС срабатывает assert response.status_code == 200

class ResponseSpecs:
    @staticmethod
    def request_ok():
        # confirm — это инструкция: "когда дадите response, проверьте, что статус 200"
        # Имя confirm выбрано просто как "подтверди". Можно было другое.
        # Важно: она принимает response, потому что assert внутри неё работает с response.status_code
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.OK, response.text
        # Возвращаем функцию confirm как объект, не вызывая её.
        # Тест получит эту функцию и передаст её в Requester.
        return confirm

    @staticmethod
    def request_created():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CREATED, response.text
        return confirm

    @staticmethod
    def request_bad_request():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.BAD_REQUEST, response.text
        return confirm

    @staticmethod
    def request_forbidden():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.FORBIDDEN, response.text

        return confirm

    @staticmethod
    def request_conflict():
        def confirm(response: Response):
            assert response.status_code == HTTPStatus.CONFLICT, response.text

        return confirm

