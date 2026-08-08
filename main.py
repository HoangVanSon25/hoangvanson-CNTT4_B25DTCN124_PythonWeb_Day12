from fastapi import FastAPI
from database import engine, Base

from models import author_model
from models import book_model

from routers import book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management API - 1-N Relationship",
    description="API quản lý sách và tác giả (Quan hệ One-to-Many)",
    version="1.0.0"
)

app.include_router(book_router.router)