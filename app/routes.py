from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas import URLCreate, URLResponse, URLStats, ErrorResponse
from app.services import (
    create_short_url,
    get_url_mapping,
    increment_clicks,
    get_all_urls,
)

router = APIRouter()


@router.post("/shorten", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
def shorten_url(url_data: URLCreate, request: Request, db: Session = Depends(get_db)):
    try:
        url_mapping = create_short_url(db, str(url_data.original_url), url_data.custom_code)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    base_url = str(request.base_url).rstrip("/")
    short_url = f"{base_url}/{url_mapping.short_code}"

    return URLResponse(
        id=url_mapping.id,
        original_url=url_mapping.original_url,
        short_code=url_mapping.short_code,
        short_url=short_url,
        clicks=url_mapping.clicks,
        created_at=url_mapping.created_at,
    )


@router.get("/stats/{short_code}", response_model=URLStats)
def get_url_stats(short_code: str, db: Session = Depends(get_db)):
    url_mapping = get_url_mapping(db, short_code)
    if not url_mapping:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return URLStats(
        id=url_mapping.id,
        original_url=url_mapping.original_url,
        short_code=url_mapping.short_code,
        short_url=f"{short_code}",
        clicks=url_mapping.clicks,
        created_at=url_mapping.created_at,
    )


@router.get("/urls", response_model=List[URLStats])
def list_urls(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    urls = get_all_urls(db, skip, limit)
    return [
        URLStats(
            id=u.id,
            original_url=u.original_url,
            short_code=u.short_code,
            short_url=f"{u.short_code}",
            clicks=u.clicks,
            created_at=u.created_at,
        )
        for u in urls
    ]