from app.cabins import get_cabin
from app.offers import weekly_offer


def test_weekly_offer_includes_discount():
    # 7 nights * 2000 = 14000, minus 10% = 12600, plus the cleaning fee 450
    assert weekly_offer(get_cabin("pine")) == 13050
