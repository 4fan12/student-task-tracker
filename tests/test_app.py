from app import valid_grade


def test_min_valid():
    assert valid_grade(0) is True


def test_max_valid():
    assert valid_grade(100) is True


def test_below_range():
    assert valid_grade(-1) is False


def test_above_range():
    assert valid_grade(101) is False


def test_bool_rejected():
    assert valid_grade(True) is False


def test_string_rejected():
    assert valid_grade("90") is False
