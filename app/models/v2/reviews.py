from sqlmodel import SQLModel
from pydantic import ConfigDict

from app.models.reviews import (
    ReviewCreate,
    ReviewUpdate,
    ReviewOut,
    ReviewDB,
)


class PageMeta(SQLModel):
    count: int
    limit: int
    offset: int
    next_offset: int | None = None
    prev_offset: int | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "count": 32,
                "limit": 10,
                "offset": 10,
                "next_offset": 20,
                "prev_offset": 0
            }
        }
    )


class ReviewsOut(SQLModel):
    items: list[ReviewOut]
    metainfo: PageMeta

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "items": [
                    {
                        "id": "8f7d2d41-1a5e-4a1c-9e4f-2f6d8b9c7a11",
                        "book_id": "5d0d4f56-9f33-4e2c-9b91-5b4b7f6a1c2d",
                        "rating": 5,
                        "text": "Очень полезная книга для изучения чистого кода."
                    }
                ],
                "metainfo": {
                    "count": 32,
                    "limit": 10,
                    "offset": 10,
                    "next_offset": 20,
                    "prev_offset": 0
                }
            }
        }
    )