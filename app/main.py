"""Web pages of the booking site."""

from datetime import date
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app import __version__
from app.bookings import BookingError, create_booking, list_bookings
from app.cabins import CABINS, get_cabin
from app.offers import weekly_offer
from app.pricing import count_nights, total_price

BASE_DIR = Path(__file__).parent

app = FastAPI(title="Cabin booking", version=__version__)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")
templates.env.globals["version"] = __version__


@app.get("/", response_class=HTMLResponse)
def index(request: Request, guests: int = 1):
    cabins = [cabin for cabin in CABINS if cabin.max_guests >= guests]
    offers = {cabin.slug: weekly_offer(cabin) for cabin in cabins}
    context = {"cabins": cabins, "guests": guests, "offers": offers}
    return templates.TemplateResponse(request=request, name="index.html", context=context)


@app.get("/cabins/{slug}", response_class=HTMLResponse)
def cabin_page(request: Request, slug: str, check_in: date | None = None, check_out: date | None = None):
    cabin = get_cabin(slug)
    if cabin is None:
        raise HTTPException(status_code=404, detail="No such cabin")
    quote = None
    if check_in and check_out:
        total = total_price(cabin.nightly_rate, check_in, check_out)
        nights = count_nights(check_in, check_out)
        nights_avg = total // nights
        quote = {
            "nights": nights,
            "nights_avg": nights_avg,
            "total": total,
        }
    context = {"cabin": cabin, "check_in": check_in, "check_out": check_out, "quote": quote}
    return templates.TemplateResponse(request=request, name="cabin.html", context=context)


@app.post("/cabins/{slug}/book")
def book_cabin(
    request: Request,
    slug: str,
    guest_name: Annotated[str, Form()],
    check_in: Annotated[date, Form()],
    check_out: Annotated[date, Form()],
    guests: Annotated[int, Form()],
):
    cabin = get_cabin(slug)
    if cabin is None:
        raise HTTPException(status_code=404, detail="No such cabin")
    try:
        create_booking(slug, guest_name, check_in, check_out, guests)
    except BookingError as error:
        context = {"cabin": cabin, "error": str(error)}
        return templates.TemplateResponse(request=request, name="cabin.html", context=context, status_code=400)
    return RedirectResponse("/bookings", status_code=303)


@app.get("/bookings", response_class=HTMLResponse)
def bookings_page(request: Request):
    return templates.TemplateResponse(request=request, name="bookings.html", context={"bookings": list_bookings()})
