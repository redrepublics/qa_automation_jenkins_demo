from conftest import calc_def_test


def test_false_result_jenkins_1(params_number_jen):
    result = calc_def_test(
        params_number_jen.a,
        params_number_jen.b, )
    assert result == 4


def test_false_result_jenkins_2(params_number_jen):
    result = calc_def_test(
        params_number_jen.a,
        params_number_jen.b, )
    assert result != 3
