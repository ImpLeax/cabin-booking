"""Web pages of the booking site."""

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app import __version__
from app.cabins import CABINS, get_cabin

BASE_DIR = Path(__file__).parent

app = FastAPI(title="Cabin booking", version=__version__)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")
templates.env.globals["version"] = __version__


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"cabins": CABINS})


@app.get("/cabins/{slug}", response_class=HTMLResponse)
def cabin_page(request: Request, slug: str):
    cabin = get_cabin(slug)
    if cabin is None:
        raise HTTPException(status_code=404, detail="No such cabin")
    return templates.TemplateResponse(request=request, name="cabin.html", context={"cabin": cabin})
