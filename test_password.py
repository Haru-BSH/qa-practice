import pytest
from password import is_valid_password


def test_min_length_ok():
    assert is_valid_password("abcd1234") is True   # 8자


def test_too_short_fails():
    assert is_valid_password("abc1234") is False   # 7자


@pytest.mark.parametrize("pw, expected", [
    ("a" * 7, False),   # 최소값 - 1
    ("a" * 8, True),    # 최소값
    ("a" * 16, True),   # 최대값
    ("a" * 17, False),  # 최대값 + 1
])
def test_boundary(pw, expected):
    assert is_valid_password(pw) is expected