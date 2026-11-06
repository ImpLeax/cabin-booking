import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_catalogue_lists_every_cabin():
    page = client.get("/")
    assert page.status_code == 200
    for name in ("Pine", "Lake", "Ridge"):
        assert name in page.text


@pytest.mark.parametrize("slug", ["pine", "lake", "ridge"])
def test_cabin_page(slug):
    assert client.get(f"/cabins/{slug}").status_code == 200


def test_unknown_cabin_is_404():
    assert client.get("/cabins/castle").status_code == 404
