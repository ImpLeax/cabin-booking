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


def test_quote_is_shown_for_chosen_dates():
    page = client.get("/cabins/pine?check_in=2027-01-10&check_out=2027-01-12")
    assert "Total:" in page.text


def test_filter_by_guests():
    page = client.get("/?guests=5")
    assert "Ridge" in page.text
    assert "Pine" not in page.text
