import pytest

from server import app


def test_server_info() -> None:
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.text == "My server"


def test_author() -> None:
    response = app.test_client().get("/author")
    assert response.status_code == 200
    assert response.json["name"] == "Дмитрий Кощуков"


@pytest.mark.parametrize(
    "query, expected",
    [("a=1&b=2", 3), ("a=0&b=-5", -5), ("a=1", None), ("a=x&b=2", None)],
)
def test_sum(query: str, expected: int | None) -> None:
    response = app.test_client().get(f"/sum?{query}")
    assert response.status_code == 200
    assert response.json == {"sum": expected}
