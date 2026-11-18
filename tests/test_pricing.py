from datetime import date

from app.pricing import count_nights, total_price


def test_check_out_day_is_not_a_night():
    assert count_nights(date(2027, 1, 10), date(2027, 1, 12)) == 2


def test_weekday_price():
    # Monday to Thursday: 3 nights * 2000 + cleaning fee 450
    assert total_price(2000, date(2027, 1, 11), date(2027, 1, 14)) == 6450


def test_weekend_surcharge():
    # Friday and Saturday nights cost 2400 each, plus the cleaning fee 450
    assert total_price(2000, date(2027, 1, 15), date(2027, 1, 17)) == 5250


def test_long_stay_discount():
    # 5 nights * 2000 + 2 nights * 2400 = 14800, minus 10% = 13320, plus the cleaning fee 450
    assert total_price(2000, date(2027, 1, 11), date(2027, 1, 18)) == 13770
