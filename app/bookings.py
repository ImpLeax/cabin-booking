"""Create and list bookings."""

from contextlib import closing
from datetime import date

from app.cabins import get_cabin
from app.db import connect


class BookingError(ValueError):
    """The booking breaks a rule; the message is shown to the guest."""


def create_booking(cabin_slug: str, guest_name: str, check_in: date, check_out: date, guests: int = 1) -> None:
    if check_out <= check_in:
        raise BookingError("Check-out must be after check-in.")
    cabin = get_cabin(cabin_slug)
    if cabin is None or not 1 <= guests <= cabin.max_guests:
        raise BookingError("Too many guests for this cabin.")
    with closing(connect()) as conn, conn:
        taken = conn.execute(
            "SELECT 1 FROM bookings WHERE cabin_slug = ? AND check_in < ? AND check_out > ?",
            (cabin_slug, check_out.isoformat(), check_in.isoformat()),
        ).fetchone()
        if taken:
            raise BookingError("These dates are already taken.")
        conn.execute(
            "INSERT INTO bookings (cabin_slug, guest_name, check_in, check_out, guests) VALUES (?, ?, ?, ?, ?)",
            (cabin_slug, guest_name, check_in.isoformat(), check_out.isoformat(), guests),
        )


def list_bookings() -> list:
    with closing(connect()) as conn:
        return conn.execute("SELECT * FROM bookings ORDER BY check_in").fetchall()
