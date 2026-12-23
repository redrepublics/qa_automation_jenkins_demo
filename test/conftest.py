import pytest


# Класс с исходными параметрами для тестирования.
# Хранит два числа, которые будут переданы в функцию.
class ParamsNumberJen:
    a = 1
    b = 2


# Фикстура pytest.
# Создаёт объект ParamsNumberJen и передаёт его в тест.
# Благодаря фикстуре не нужно создавать объект вручную внутри теста.
@pytest.fixture
def params_number_jen():
    return ParamsNumberJen()


# Функция, которую будем тестировать.
# Принимает два числа и возвращает их сумму.
def calc_def_test(a, b):
    return a + b