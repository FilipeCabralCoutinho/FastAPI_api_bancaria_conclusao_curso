from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
from src.controllers.controllers import router


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Servidor iniciando, criando tabelas...")
    await create_tables()
    print("Tabelas criadas. Servidor pronto.")

    yield
    print("Servidor finalizando.")

app = FastAPI(lifespan=lifespan)

app.include_router(router)
