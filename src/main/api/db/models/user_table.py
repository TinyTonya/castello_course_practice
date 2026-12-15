from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from src.main.api.db.base import Base

class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True)
    username: Mapped[String] = mapped_column(String, unique = True, nullable = False)
    password: Mapped[String] = mapped_column(String, nullable = False)
    role: Mapped[String] = mapped_column(String, nullable = False)
    deleted_at: Mapped[DateTime] = mapped_column(DateTime)

    #можно восп магическим методом. он нужен для удобного отображения объктов.
    #пропишем логику для красивого вывода объекта.
    # при выводе экземпляра юзер в консоль или в логах будут видны красивые поля, иначе - менее читаемые
    def __repr__(self):
        return f"<User(id={self.id}, username={self.username}), role={self.role}, deleted_at={self.deleted_at}>"
    #теперь надо сделать круд операцию, которая понадобится в тесте. 

