from app.pricing import total_price


def test_total_price():
    # 3 nights * 2000 + cleaning fee 450
    assert total_price(2000, 3) == 6450
