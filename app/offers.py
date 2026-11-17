"""Ready-made offers for the catalogue page."""

from app.cabins import Cabin
from app.pricing import total_price


def weekly_offer(cabin: Cabin) -> int:
    """Price of a full week, with the long-stay discount."""
    return total_price(cabin.nightly_rate, 7)
