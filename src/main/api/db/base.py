from sqlalchemy.orm import DeclarativeBase

#Base = DeclarativeBase() - в видео ментор пишет так, а в теории обучения это был класс, наследующий от DeclarativeBase. как правильно?
class Base(DeclarativeBase):
    pass

