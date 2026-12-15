#Звёздный импорт затаскивает функции-фикстуры в пространство имён conftest.py, а conftest.py в корне виден всем тестам проекта.
#сам файл ничего не делает «для теста» — это только каталог объявлений.

from src.main.api.fixtures import *

from src.main.api.fixtures.admin_fixture import *
from src.main.api.fixtures.user_fixture import *
from src.main.api.fixtures.api_fixture import *
from src.main.api.fixtures.object_fixture import *
from src.main.api.fixtures.db_fixture import *

