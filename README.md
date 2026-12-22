# Bank API Tests

Автотесты REST API учебного банковского сервиса: pytest + requests + Pydantic + SQLAlchemy + Allure.

Проект проверяет полный пользовательский путь банковского приложения — от создания пользователя и логина до переводов между счетами и погашения кредита, — а результат каждой операции сверяется не только с ответом API, но и с состоянием базы данных.

## Стек

| Библиотека | Зачем |
|---|---|
| `pytest` | запуск тестов, фикстуры, маркеры |
| `requests` | HTTP-клиент |
| `pydantic` | валидация и моделирование запросов и ответов |
| `SQLAlchemy` | работа с PostgreSQL напрямую из тестов |
| `psycopg2-binary` | драйвер PostgreSQL для SQLAlchemy |
| `allure-pytest` | шаги и отчёты Allure |
| `rstr` | генерация случайных строк для тестовых данных |

## Требования

- Python 3.11+
- Docker Desktop — для запуска тестируемого сервиса
- Свободные порты `4111` (API) и `5432` (PostgreSQL)

## Как поднять тестируемый сервис

Сервис и его база данных поставляются одним Docker-образом. Скачать и запустить:

```bash
docker pull clausmerderet/bank_api:latest
docker run -d -p 4111:4111 -p 5432:5432 --name bank_api clausmerderet/bank_api:latest
```

Проверка, что сервис поднялся: открыть в браузере `http://localhost:4111/api/swagger` — должна открыться документация Swagger. В ней выполнить логин админом (`adminUsername` / `adminPassword` из `resources/urls.properties`): ответ `200` означает, что сервис и база данных работают.


Остановить и удалить контейнер:

```bash
docker stop bank_api
docker rm bank_api
```

## Установка зависимостей

```bash
python -m venv .venv
source .venv/Scripts/activate      # Windows (Git Bash)
# .venv\Scripts\activate           # Windows (PowerShell)
# source .venv/bin/activate        # Linux / macOS

pip install -r requirements.txt
```

## Настройка

Адреса и учётные данные хранятся в `resources/urls.properties`:

```properties
backendUrl=http://localhost:4111/api
databaseUrl=postgresql+psycopg2://<user>:<password>@localhost:5432/<db>
adminUsername=<admin>
adminPassword=<password>
```

Данные соответствуют учётной записи администратора в контейнере `bank_api`. Файл читается классом `Config` (паттерн Singleton) — конфиг загружается один раз при первом обращении, дальше отдаётся из памяти.

## Запуск тестов

```bash
pytest -m api                      # все API-тесты
pytest src/main/api/tests/create_user_test.py    # один файл
pytest -m api -v                  # с именами тестов
```

С отчётом Allure:

```bash
pytest -m api --alluredir=allure-results
allure serve allure-results
```

## Структура проекта

```
src/main/api/
  tests/        — сами тесты, по файлу на эндпоинт
  steps/        — шаги сценариев (user_steps, admin_steps, base_steps)
  foundation/   — HTTP-слой: endpoint, crud_endpoint, http_requester, requesters/
  specs/        — request_specs и response_specs: описание и проверка полей
  models/       — Pydantic-модели запросов и ответов
  fixtures/     — фикстуры: api_manager, db_session, admin, user, object
  db/           — SQLAlchemy: engine, sessionmaker, модели таблиц, CRUD
  generators/   — генерация случайных тестовых данных
  classes/      — ApiManager: единая точка доступа к шагам
  configs/      — Config: чтение resources/urls.properties
```

Слои разделены по ответственности: тест описывает сценарий, `steps` — шаги, `foundation` — HTTP, `specs`/`models` — контракт запроса и ответа, `db` — проверки в базе.

## Что покрыто

13 тестов в 7 файлах:

| Область | Тесты |
|---|---|
| Пользователи | создание валидного пользователя (+ проверка записи в БД); создание с невалидным username/password |
| Логин | логин админом; логин обычным пользователем |
| Счета | создание счёта |
| Депозит | пополнение счёта; пополнение на сумму вне лимитов |
| Переводы | перевод между счетами; перевод на сумму вне лимитов |
| Кредиты | запрос кредита; запрос кредита пользователем без прав; погашение кредита; повторное погашение |

Проверяются три уровня: код и тело ответа (через `response_specs` и Pydantic-модели), бизнес-результат операции (баланс, статус кредита) и состояние базы данных.

## Примечания

- Все данные для тестов генерируются случайно (`RandomModelGenerator`), поэтому тесты не зависят друг от друга и запускаются в любом порядке.
- Учётные данные в `resources/urls.properties` относятся к учебному локальному сервису. В боевом проекте они выносятся в переменные окружения (`.env` + `python-dotenv`) и не попадают в репозиторий.
