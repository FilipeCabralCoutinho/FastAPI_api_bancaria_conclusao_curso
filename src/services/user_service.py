from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src import security
from src.models import models
from src.schemas import schemas


async def get_user_by_username(db: AsyncSession, username: str):
    """
    Busca um usuário pelo username.
    """
    query = select(models.User).where(models.User.username == username)
    result = await db.execute(query)
    return result.scalars().first()


async def create_user(db: AsyncSession, user: schemas.UserCreate):
    """
    Cria um novo usuário no banco de dados.
    """
    hashed_password = security.get_password_hash(user.password)

    db_user = models.User(username=user.username,
                          hashed_password=hashed_password)

    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)

    return db_user
