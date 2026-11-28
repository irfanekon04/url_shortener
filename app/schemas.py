from pydantic import BaseModel, HttpUrl, Field
from typing import Optional
from datetime import datetime


class URLCreate(BaseModel):
    original_url: HttpUrl = Field(..., description="The original URL to shorten")
    custom_code: Optional[str] = Field(None, min_length=3, max_length=10, pattern="^[a-zA-Z0-9_-]+$")


class URLResponse(BaseModel):
    id: int
    original_url: str
    short_code: str
    short_url: str
    clicks: int
    created_at: datetime

    model_config = {"from_attributes": True}


class URLStats(BaseModel):
    id: int
    original_url: str
    short_code: str
    short_url: str
    clicks: int
    created_at: datetime

    model_config = {"from_attributes": True}


class ErrorResponse(BaseModel):
    detail: str