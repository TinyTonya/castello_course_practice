from typing import List, Any


class BaseSteps:#Я храню корзину в self.created_obj и передаю её наследникам через __init__, который они не переопределяют
    def __init__(self, created_obj: List[Any]):
        self.created_obj = created_obj
        #self.user_steps = UserSteps(created_obj)