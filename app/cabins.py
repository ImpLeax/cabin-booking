"""The cabin catalogue."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Cabin:
    slug: str
    name: str
    description: str
    nightly_rate: int
    max_guests: int


CABINS = [
    Cabin("pine", "Pine", "A small cabin for two at the edge of the forest.", 2000, 2),
    Cabin("lake", "Lake", "Wide windows, a terrace and a view of the water.", 2600, 4),
    Cabin("ridge", "Ridge", "The largest cabin, high on the slope, with a sauna.", 3200, 6),
]


def get_cabin(slug: str) -> Cabin | None:
    return next((cabin for cabin in CABINS if cabin.slug == slug), None)
