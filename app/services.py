import random
import string
from typing import Optional
from sqlalchemy.orm import Session
from app.models import URLMapping


def generate_short_code(length: int = 6) -> str:
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))


def create_short_url(db: Session, original_url: str, custom_code: Optional[str] = None) -> URLMapping:
    if custom_code:
        existing = db.query(URLMapping).filter(URLMapping.short_code == custom_code).first()
        if existing:
            raise ValueError(f"Custom code '{custom_code}' already exists")
        short_code = custom_code
    else:
        short_code = generate_short_code()
        while db.query(URLMapping).filter(URLMapping.short_code == short_code).first():
            short_code = generate_short_code()

    url_mapping = URLMapping(
        original_url=original_url,
        short_code=short_code,
    )
    db.add(url_mapping)
    db.commit()
    db.refresh(url_mapping)
    return url_mapping


def get_url_mapping(db: Session, short_code: str) -> Optional[URLMapping]:
    return db.query(URLMapping).filter(URLMapping.short_code == short_code).first()


def increment_clicks(db: Session, url_mapping: URLMapping) -> URLMapping:
    url_mapping.clicks += 1
    db.commit()
    db.refresh(url_mapping)
    return url_mapping


def get_all_urls(db: Session, skip: int = 0, limit: int = 100):
    return db.query(URLMapping).order_by(URLMapping.created_at.desc()).offset(skip).limit(limit).all()