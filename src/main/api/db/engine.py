#движок sqlalchemy который будет управлять соединениями с БД

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.main.api.configs.config import Config

#теперь мы можем создать подключение к БД, но для этого надо прописать строку, по которой мы будем коннектиться. в url.properties добавим данные бд
#открыть соединение
engine = create_engine(Config.fetch("databaseUrl"), echo = False) #echo=False отключает логирование sql-запросов
SessionLocal=sessionmaker(bind=engine) #фабрика сессий. знает к какому движку привязана сессия. нужна для создания объекта сессии, чтобы мы могли работать с БД
#после этого создадим новую папку фикстур для БД