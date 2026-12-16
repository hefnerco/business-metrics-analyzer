from unittest.mock import patch

from fastapi.testclient import TestClient

from src.api.main import app
from test_services import payload


def test_import_is_repeatable(uow):
    rows = [payload(revenue=1200), payload(revenue=600)]
    with patch("src.api.main.UnitOfWork", return_value=uow):
        client = TestClient(app)
        url = "/sales/import/2026-01"
        assert client.post(url, json=rows).json() == {"imported": 2, "repeated": False}
        assert client.post(url, json=rows[::-1]).json() == {"imported": 2, "repeated": True}
        assert client.post(url, json=[payload()]).status_code == 409
        assert len(client.get("/sales", params={"month": "2026-01"}).json()) == 2


def test_failed_import_leaves_database_unchanged(uow):
    with patch("src.api.main.UnitOfWork", return_value=uow):
        client = TestClient(app)
        url = "/sales/import/2026-01"
        assert client.post(url, json=[payload(), payload(product_id=99)]).status_code == 422
        assert client.get("/sales", params={"month": "2026-01"}).json() == []
        assert client.post(url, json=[payload()]).json() == {"imported": 1, "repeated": False}
