from sqlalchemy.orm.session import Session

from src.main.api.db.models.user_table import User


class UserCrudDb:
    @staticmethod #от ментора: чтобы не создавать экз класса в тесте,а сразу через класс обращаться. Вопрос: все еще не понимаю, как я должна размышлять, чтобы прийти к решению "а, это должен быть статикметод"?
    def get_user_by_username(db: Session, username: str):
        return db.query(User).filter_by(username=username).first()
        #db - наша сессия, которую мы создали в фикструе, через которую мы обращаемся к табличке
        #guery - создание объекта запроса, с помощью которого мы получим данные из бд.
        #(User) -название таблицы
        #filter_by - поиск по
        #first - говорит о том, что нужно вернуть первый объект, который удовл условию

    #теперь можем перейти в тест и после ассертов проверять, что созданный юзер есть в БД в таблице юзер

""" как создать нового юзера через БД
    @staticmethod
    def create_user(db: Session, username: str, password: str, role: str):
        user = User(username=username, password=password, role=role)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user"""