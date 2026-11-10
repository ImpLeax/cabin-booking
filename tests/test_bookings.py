from datetime import date

import pytest

from app.bookings import BookingError, create_booking, list_bookings


def test_booking_is_saved():
    create_booking("pine", "Marta", date(2027, 1, 10), date(2027, 1, 12))
    assert [row["guest_name"] for row in list_bookings()] == ["Marta"]


def test_overlapping_dates_are_rejected():
    create_booking("pine", "Marta", date(2027, 1, 10), date(2027, 1, 12))
    with pytest.raises(BookingError):
        create_booking("pine", "Ivan", date(2027, 1, 11), date(2027, 1, 13))


def test_new_guest_can_arrive_on_check_out_day():
    create_booking("pine", "Marta", date(2027, 1, 10), date(2027, 1, 12))
    create_booking("pine", "Ivan", date(2027, 1, 12), date(2027, 1, 13))
    assert len(list_bookings()) == 2


def test_check_out_must_be_after_check_in():
    with pytest.raises(BookingError):
        create_booking("pine", "Marta", date(2027, 1, 12), date(2027, 1, 10))


def test_guest_limit():
    with pytest.raises(BookingError):
        create_booking("pine", "Marta", date(2027, 1, 10), date(2027, 1, 12), guests=3)
