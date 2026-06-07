from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Импортируем роутер из endpoints.py
from app.api.endpoints import router

app = FastAPI(
    title="Energy Loss Analyzer API",
    description="API для расчёта потерь энергии в линиях электропередачи",
    version="1.0.0"
)

# Настраиваем CORS, чтобы React (localhost:5173) мог обращаться к бэкенду
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "*"  # для теста можно оставить, потом убрать
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем все эндпоинты без префикса
app.include_router(router)

# Тестовый корневой эндпоинт
@app.get("/")
def root():
    return {
        "message": "Backend работает! Перейди на /docs для Swagger",
        "status": "online"
    }

# Тестовый эндпоинт (уже был)
@app.get("/test")
def test_endpoint():
    return {"status": "ok", "answer": 42}