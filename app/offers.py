"""Ready-made offers for the catalogue page."""

from datetime import date, timedelta

from app.cabins import Cabin
from app.pricing import total_price


def weekly_offer(cabin: Cabin) -> int:
    """Price of a full week, with the long-stay discount."""
    # Any week has one Friday and one Saturday night, so the start date does not matter.
    start = date(2027, 1, 11)
    return total_price(cabin.nightly_rate, start, start + timedelta(days=7))
