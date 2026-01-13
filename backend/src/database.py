from typing import Generator
from sqlmodel import create_engine, Session, SQLModel
from decouple import config

DATABASE_URL = config("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=config("LOG_LEVEL", default="INFO") == "DEBUG")


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


def init_db():
    SQLModel.metadata.create_all(engine)
