from src.main.api.models.base_model import BaseModel

#Я договор: id: int, username: str, password: str, role: str.
# Если сервер пришлёт id: "abc" — я брошу ValidationError, и это увидят до теста
class CreateUserResponse(BaseModel):
    id: int
    username: str
    password: str
    role: str

