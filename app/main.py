from fastapi import FastAPI

from app.core.settings import settings
from app.core.middlewares import add_deprecation_headers
from app.api.v1.routers import router as v1_router
from app.api.v2.routers import router as v2_router

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

base_prefix = settings.API_PREFIX

openapi_tags_v1 = [
    {
        "name": "Books v1",
        "description": "Методы для работы с книгами."
    },
    {
        "name": "Reviews v1",
        "description": "Методы для работы с отзывами на книги."
    },
]

openapi_tags_v2 = [
    {
        "name": "Books v2",
        "description": "Актуальные методы для работы с книгами. "
    },
    {
        "name": "Reviews v2",
        "description": "Актуальные методы для работы с отзывами. "
    }
]

app_v1 = FastAPI(
    title=f"{settings.APP_TITLE} (v1)",
    summary="Устаревающая версия Books API",
    description=(
        "Версия API, сохраненная для обратной совместимости.\n"
        "- Использует старый формат возвращения списка книг: `data` и `count`\n\n"
        "- Для клиентов возвращаются заголовки `Deprecation` и `Sunset`"
    ),
    version="1.0",
    openapi_tags=openapi_tags_v1,
)
app_v1.include_router(v1_router)
add_deprecation_headers(app_v1)

app_v2 = FastAPI(
    title=f"{settings.APP_TITLE} (v2)",
    summary="Актуальная версия Books API",
    description=(
        "Основная актуальная версия API.\n"
        "- Использует улучшенный формат возвращения списка книг: `items` и `metainfo`\n"
        "- Рекомендуется для новых клиентов"
    ),
    version="2.0",
    openapi_tags=openapi_tags_v2,
)
app_v2.include_router(v2_router)

app.mount(f"{base_prefix}/v2", app_v2)
app.mount(base_prefix, app_v1)