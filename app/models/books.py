from uuid import UUID, uuid4
from typing import TYPE_CHECKING

from pydantic import ConfigDict
from sqlmodel import Field, SQLModel, Relationship

from app.domain.book import BookGenre

if TYPE_CHECKING:
    from app.models.reviews import ReviewDB


class BookBase(SQLModel):
    title: str = Field(min_length=1, max_length=200, description="Название")
    author: str = Field(min_length=1, max_length=120, description="Имя автора")
    published_year: int = Field(ge=1000, description="Год публикации")
    genre: BookGenre = Field(description="Жанр")
    description: str | None = Field(default=None, max_length=5000, description="Краткое описание или аннотация")
    page_count: int | None = Field(default=None, ge=1, description="Количество страниц")


class BookCreate(BookBase):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Чистый код: создание, анализ и рефакторинг",
                "author": "Роберт Мартин",
                "published_year": 2008,
                "genre": "science",
                "description": "Книга о принципах написания качественного кода.",
                "page_count": 464
            }
        }
    )


class BookUpdate(BookBase):
    title: str | None = Field(default=None, min_length=1, max_length=200, description="Название")
    author: str | None = Field(default=None, min_length=1, max_length=120, description="Имя автора")
    published_year: int | None = Field(default=None, ge=1000, description="Год публикации")
    genre: BookGenre | None = Field(default=None, description="Жанр")


class BookOut(BookBase):
    id: UUID

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "5d0d4f56-9f33-4e2c-9b91-5b4b7f6a1c2d",
                "title": "Чистый код: создание, анализ и рефакторинг",
                "author": "Роберт Мартин",
                "published_year": 2008,
                "genre": "science",
                "description": "Книга о принципах написания качественного кода.",
                "page_count": 464
            }
        }
    )


class BooksOut(SQLModel):
    data: list[BookOut]
    count: int


class BookDB(BookBase, table=True):
    __tablename__ = "books"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    reviews: list["ReviewDB"] = Relationship(back_populates="book", passive_deletes="all")