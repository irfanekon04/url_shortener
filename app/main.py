from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.requests import Request
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.models import URLMapping
from app.routes import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="URL Shortener",
    description="A simple URL shortener service built with FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(api_router, prefix="/api")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.get("/{short_code}")
def redirect_to_original(short_code: str, db: Session = Depends(get_db)):
    url_mapping = db.query(URLMapping).filter(URLMapping.short_code == short_code).first()
    if not url_mapping:
        raise HTTPException(status_code=404, detail="Short URL not found")

    url_mapping.clicks += 1
    db.commit()
    return RedirectResponse(url=url_mapping.original_url, status_code=302)