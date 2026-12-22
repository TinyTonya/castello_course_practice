from typing import List, Any

from src.main.api.steps.admin_steps import AdminSteps
from src.main.api.steps.user_steps import UserSteps

# централизованный помощник, который имеет доступ к шагам и может передавать им какие-то доп данные
# вопрос: как обращаться к этому классу в наших тестах и откуда брать created_obj - в дело вступают фикстуры
class ApiManager: #У меня два инструмента: admin_steps и user_steps. Я их создаю при рождении и каждому отдаю одну и ту же корзину. Больше ничего не делаю
    def __init__(self, created_obj: List[Any]):
        self.admin_steps = AdminSteps(created_obj)
        self.user_steps = UserSteps(created_obj)
