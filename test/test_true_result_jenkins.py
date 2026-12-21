import pytest

from conftest import calc_def_test

def test_true_result_jenkins_1(params_number_jen):
    result = calc_def_test(
        params_number_jen.a,
        params_number_jen.b, )
    assert result == 3

def test_true_result_jenkins_2(params_number_jen):
    result = calc_def_test(
        params_number_jen.a,
        params_number_jen.b, )
    assert result != 1

@pytest.mark.skip
def test_true_result_jenkins_3(params_number_jen):
    result = calc_def_test(
        params_number_jen.a,
        params_number_jen.b, )
    assert result != 1