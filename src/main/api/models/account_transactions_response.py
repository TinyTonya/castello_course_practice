from datetime import datetime

from pydantic import Field

from src.main.api.models.base_model import BaseModel


class Transactions(BaseModel):
    transaction_id: int = Field(alias="transactionId")
    type: str
    amount: float
    from_account_id: int | None = Field(alias="fromAccountId")
    to_account_id: int = Field(alias="toAccountId")
    created_at: str = Field(alias="createdAt")

class AccountTransactionsResponse(BaseModel):
    id: int
    number: str
    balance: float
    transactions: list[Transactions] #потому что в сваггере не словарь а список со словарями