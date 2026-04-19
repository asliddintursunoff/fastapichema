
from sqlalchemy.ext.asyncio import AsyncSession,create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from app.core.config import DATABASE_SETTINGS

engine = create_async_engine(
    url=DATABASE_SETTINGS.ASYNC_DB_LINK,
    pool_size = 5,
    max_overflow = 15,
    pool_timeout = 30

)

async_session = sessionmaker(
        engine,
        class_ = AsyncSession,
        expire_on_commit=False
    )

async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            session.close()


async def create_db_tables():
    from app import models
    async with engine.begin() as connection:
        await connection.run_sync(SQLModel.metadata.create_all)

