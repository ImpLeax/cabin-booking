"""Price rules. All amounts are whole hryvnias."""

from datetime import date, timedelta

CLEANING_FEE = 450
WEEKEND_SURCHARGE_PERCENT = 20
WEEKEND_NIGHTS = {4, 5}  # Friday and Saturday
LONG_STAY_NIGHTS = 7
LONG_STAY_DISCOUNT_PERCENT = 10


def count_nights(check_in: date, check_out: date) -> int:
    """Number of nights between two dates: 10 Jan to 12 Jan is 2 nights."""
    nights = (check_out - check_in).days
    return max(nights, 0)


def total_price(nightly_rate: int, check_in: date, check_out: date) -> int:
    """Full price of a stay."""
    nights = count_nights(check_in, check_out)
    subtotal = 0
    for offset in range(nights):
        subtotal += nightly_rate
        if (check_in + timedelta(days=offset)).weekday() in WEEKEND_NIGHTS:
            subtotal += nightly_rate * WEEKEND_SURCHARGE_PERCENT // 100
    if nights >= LONG_STAY_NIGHTS:
        subtotal -= subtotal * LONG_STAY_DISCOUNT_PERCENT // 100
    return subtotal + CLEANING_FEE
