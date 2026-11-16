from datetime import date

from app.pricing import count_nights, total_price


def test_check_out_day_is_not_a_night():
    assert count_nights(date(2027, 1, 10), date(2027, 1, 12)) == 2


def test_total_price():
    # 3 nights * 2000 + cleaning fee 450
    assert total_price(2000, 3) == 6450
