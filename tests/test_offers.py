from app.cabins import get_cabin
from app.offers import weekly_offer


def test_weekly_offer_includes_discount():
    # 5 nights * 2000 + 2 nights * 2400 = 14800, minus 10% = 13320, plus the cleaning fee 450
    assert weekly_offer(get_cabin("pine")) == 13770
