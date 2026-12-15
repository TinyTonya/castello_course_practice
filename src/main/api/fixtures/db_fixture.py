import pytest
from src.main.api.db.engine import SessionLocal, engine

@pytest.fixture(scope="function") #чтобы каждый тест работал в рамках своей сессии
def db_session():
    #создаем соединение с БД через движок
    connection = engine.connect()
    #создание транзакции - контейнер операций с БД. То есть вставки, удаления - все это в рамках одной транзакции будет осуществляться
    transaction = connection.begin()
    #наше соединение
    session = SessionLocal(bind=connection)
    try:
        yield session #отдаем сессию
    finally: #всегда закрываем сессию, откатываем транзакцию(изменения из теста), закрываем соединение с БД
        session.close()
        transaction.rollback()
        connection.close()
        #теперь можно перейти к созданию самих ОРМ моделей
