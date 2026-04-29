from uuid import UUID

from fastapi import APIRouter, HTTPException, Path, Query

from app.core.database import SessionDep
from app.models.books import BookCreate, BookOut, BookUpdate, BookGenre, BooksOut
from app.services.books import book_service, ValidationServiceError

router = APIRouter(prefix="/books", tags=["Books v1"])


@router.post(
    "",
    response_model=BookOut,
    summary="Создать книгу",
    description="Создает новую книгу. Использует базовую схему книги и возвращает созданную запись.",
    response_description="Созданная книга",
    responses={
        422: {
            "description": "Ошибка бизнес-валидации",
            "content": {
                "application/json": {
                    "example": {"detail": "Поле 'title' не может быть пустым"}
                }
            },
        }
    },
)
async def create_book(payload: BookCreate, session: SessionDep):
    try:
        return await book_service.create(session, payload)
    except ValidationServiceError as e:
        raise HTTPException(status_code=422, detail=str(e))


@router.get(
    "",
    response_model=BooksOut,
    summary="Получить список книг",
    description=(
        "Возвращает список книг в формате v1.\n\n"
        "В этой версии список возвращается в старом контракте: `data` и `count`."
    ),
    response_description="Список книг и общее количество найденных записей"
)
async def list_books(
    session: SessionDep,
    q: str | None = Query(default=None, description="Поиск по названию книги или имени автора"),
    genre: BookGenre | None = Query(default=None, description="Фильтр по жанру"),
    year_from: int | None = Query(default=None, description="Нижняя граница года публикации"),
    year_to: int | None = Query(default=None, description="Верхняя граница года публикации"),
    limit: int = Query(default=50, ge=1, description="Максимальное количество записей в ответе"),
    offset: int = Query(default=0, ge=0, description="Сколько записей пропустить"),
):
    try:
        books, count = await book_service.list_with_count(
            session=session,
            q=q,
            genre=genre,
            year_from=year_from,
            year_to=year_to,
            limit=limit,
            offset=offset,
        )
    except ValidationServiceError as e:
        raise HTTPException(status_code=422, detail=str(e))

    return {"data": books, "count": count}


@router.get(
    "/{book_id}",
    response_model=BookOut,
    summary="Получить книгу по ID",
    description="Возвращает одну книгу по ее идентификатору.",
    response_description="Найденная книга",
    responses={
        404: {
            "description": "Книга не найдена",
            "content": {
                "application/json": {
                    "example": {"detail": "Book not found"}
                }
            },
        }
    },
)
async def get_book(
    session: SessionDep,
    book_id: UUID = Path(description="Уникальный идентификатор книги")
):
    book = await book_service.get(session, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.patch("/{book_id}", response_model=BookOut)
async def update_book(book_id: UUID, payload: BookUpdate, session: SessionDep):
    try:
        book = await book_service.update(session, book_id, payload)
    except ValidationServiceError as e:
        raise HTTPException(status_code=422, detail=str(e))

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.delete("/{book_id}")
async def delete_book(book_id: UUID, session: SessionDep):
    ok = await book_service.delete(session, book_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"status": "deleted"}