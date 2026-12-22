from sqlalchemy import Integer,Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.main.api.db.base import Base


class Credit(Base):
    __tablename__ = 'credit'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    account_id: Mapped[int] = mapped_column(Integer, ForeignKey('account.id'), unique=True, nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    term_months: Mapped[int] = mapped_column(Integer, nullable=False)
    balance: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime, nullable=False)

    def __repr__(self):
        return f'<Credit(id= {self.id}, account_id={self.account_id}, amount={self.amount}, term_months={self.term_months}, balance={self.balance}, created_at={self.created_at})>'