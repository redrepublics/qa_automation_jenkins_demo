import pytest


class ParamsNumberJen:
    a = 1
    b = 2



@pytest.fixture
def params_number_jen():
    return ParamsNumberJen()


def calc_def_test(a, b):
    return a + b