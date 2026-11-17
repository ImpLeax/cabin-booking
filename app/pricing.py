"""Price rules. All amounts are whole hryvnias."""

from datetime import date

CLEANING_FEE = 450
LONG_STAY_NIGHTS = 7
LONG_STAY_DISCOUNT_PERCENT = 10


def count_nights(check_in: date, check_out: date) -> int:
    """Number of nights between two dates: 10 Jan to 12 Jan is 2 nights."""
    nights = (check_out - check_in).days
    return max(nights, 0)


def total_price(nightly_rate: int, nights: int) -> int:
    """Full price of a stay."""
    subtotal = nightly_rate * nights
    if nights >= LONG_STAY_NIGHTS:
        subtotal -= subtotal * LONG_STAY_DISCOUNT_PERCENT // 100
    return subtotal + CLEANING_FEE
