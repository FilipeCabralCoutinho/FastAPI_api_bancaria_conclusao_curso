from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from src import security
from src.schemas import schemas
from src.services import account_service
from src.services import user_service

router = APIRouter(prefix="/accounts")


@router.post("/users/", response_model=schemas.User, status_code=201)
async def create_new_user(user: schemas.UserCreate,
                          db: AsyncSession = Depends(get_db)):
    """
    Endpoint para registrar um novo usuário.
    """
    db_user = await user_service.get_user_by_username(db,
                                                      username=user.username)
    if db_user:
        raise HTTPException(status_code=400,
                            detail="Username already registered")

    return await user_service.create_user(db=db, user=user)