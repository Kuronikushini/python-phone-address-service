from fastapi import FastAPI

from src.routes import router

app = FastAPI(
    title="Phone-Address Service",
    description="Микросервис для хранения и управления связками 'телефон-адрес' в Redis.",
    version="1.0.0"
)

app.include_router(
    router
)
