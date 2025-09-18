from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///./bank.sqlite"

engine = create_async_engine(DATABASE_URL,
                             connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False,
                            autoflush=False,
                            bind=engine,
                            class_=AsyncSession)

Base = declarative_base()


async def get_db():
    async with SessionLocal() as db:
        yield db
