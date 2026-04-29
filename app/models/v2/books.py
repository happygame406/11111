from pydantic import ConfigDict
from sqlmodel import SQLModel

from app.models.books import (
    BookCreate,
    BookUpdate,
    BookOut,
    BookDB,
    BookGenre,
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
                "count": 125,
                "limit": 20,
                "offset": 40,
                "next_offset": 60,
                "prev_offset": 20
            }
        }
    )


class BooksOut(SQLModel):
    items: list[BookOut]
    metainfo: PageMeta

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "items": [
                    {
                        "id": "5d0d4f56-9f33-4e2c-9b91-5b4b7f6a1c2d",
                        "title": "Чистый код: создание, анализ и рефакторинг",
                        "author": "Роберт Мартин",
                        "published_year": 2008,
                        "genre": "science",
                        "description": "Книга о принципах написания качественного кода.",
                        "page_count": 464
                    }
                ],
                "metainfo": {
                    "count": 125,
                    "limit": 20,
                    "offset": 40,
                    "next_offset": 60,
                    "prev_offset": 20
                }
            }
        }
    )