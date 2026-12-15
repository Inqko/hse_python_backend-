import pytest

from controllers import operation


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (-3, -2, -5),
        (0, 0, 0),
        (None, 2, None),
        (1, None, None),
        (None, None, None),
    ],
)
def test_operation(a: int | None, b: int | None, expected: int | None) -> None:
    assert operation(a, b) == expected
