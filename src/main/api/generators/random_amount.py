import random

from src.main.api.generators.creation_rule import CreationRule


class RandomAmount(CreationRule):
    pass


MIN_DEPOSIT = 1000
MAX_DEPOSIT = 9000
MIN_TRANSFER = 500
MAX_TRANSFER = 10000
MIN_CREDIT = 5000
MAX_CREDIT = 15000


def random_deposit_amount() -> float:
    return round(random.uniform(MIN_DEPOSIT, MAX_DEPOSIT), 2)


def random_credit_amount() -> float:
    return round(random.uniform(MIN_CREDIT, MAX_CREDIT), 2)


def random_transfer_amount_and_initial_deposit() -> tuple[float, float]:
    """генерим сумму трансфера. вычисляем макс сумму остатка на счете (исходя из ограничений на депозит).
        генерим сумму остатка на счете в границах от нуля до макс_остатка
        собираем баланс "счета-источника до перевода" = сумма трансфера + сумма остатка"""
    transfer_amount = round(random.uniform(MIN_TRANSFER, MAX_TRANSFER), 2)
    max_remaining = MAX_DEPOSIT - transfer_amount
    remaining = round(random.uniform(0, max_remaining), 2)

    source_balance = round(transfer_amount + remaining, 2)
    return transfer_amount, source_balance
