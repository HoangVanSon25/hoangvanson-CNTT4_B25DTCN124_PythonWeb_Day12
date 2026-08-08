from pydantic import BaseModel, ConfigDict


class AuthorResponseSchema(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class BookBaseSchema(BaseModel):
    title: str
    price: float


class BookCreateSchema(BookBaseSchema):
    author_id: int


class BookResponseSchema(BookBaseSchema):
    id: int
    author_id: int
    author: AuthorResponseSchema

    model_config = ConfigDict(from_attributes=True)
