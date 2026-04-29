from uuid import UUID, uuid4
from typing import TYPE_CHECKING

from pydantic import ConfigDict
from sqlmodel import Field, SQLModel, Relationship

if TYPE_CHECKING:
    from app.models.books import BookDB


class ReviewBase(SQLModel):
    rating: int = Field(ge=1, le=5, description="Оценка книги по шкале от 1 до 5")
    text: str | None = Field(default=None, max_length=2000, description="Текстовый комментарий к книге")


class ReviewCreate(ReviewBase):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "rating": 5,
                "text": "Очень полезная книга для изучения чистого кода."
            }
        }
    )


class ReviewOut(ReviewBase):
    id: UUID
    book_id: UUID

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": "8f7d2d41-1a5e-4a1c-9e4f-2f6d8b9c7a11",
                "book_id": "5d0d4f56-9f33-4e2c-9b91-5b4b7f6a1c2d",
                "rating": 5,
                "text": "Очень полезная книга для изучения чистого кода."
            }
        }
    )


class ReviewUpdate(SQLModel):
    rating: int | None = Field(default=None, ge=1, le=5, description="Оценка книги по шкале от 1 до 5")
    text: str | None = Field(default=None, max_length=2000, description="Текстовый комментарий к книге")


class ReviewsOut(SQLModel):
    data: list[ReviewOut]
    count: int


class ReviewDB(ReviewBase, table=True):
    __tablename__ = "reviews"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    book_id: UUID = Field(foreign_key="books.id", nullable=False, ondelete="CASCADE")

    book: "BookDB" = Relationship(back_populates="reviews")