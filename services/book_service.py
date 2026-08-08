from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.book_model import BookModel
from models.author_model import AuthorModel
from schemas.book_schema import BookCreateSchema


def create_book(db: Session, book_in: BookCreateSchema):
    author_existing = db.query(AuthorModel).filter(
        AuthorModel.id == book_in.author_id).first()

    if not author_existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Mã tác giả author_id = {book_in.author_id} không tồn tại trong hệ thống CSDL!"
        )

    new_book = BookModel(**book_in.model_dump())

    try:
        db.add(new_book)
        db.commit()
        db.refresh(new_book)
        return new_book
    except Exception as e:
        db.rollback()
        raise e
