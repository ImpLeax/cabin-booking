from app.pricing import total_price


def test_total_price():
    assert total_price(2000, 3) == 6000
