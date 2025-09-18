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


@router.post("/{account_id}/transactions",
             response_model=schemas.Account,
             status_code=201)
async def register_transaction(account_id: int,
                               transaction_data: schemas.TransactionCreate,
                               db: AsyncSession = Depends(get_db)):

    response = await account_service.transaction_execute(
        db=db,
        transaction_data=transaction_data,
        account_id=account_id
        )

    if isinstance(response, dict) and "error" in response:
        raise HTTPException(status_code=400, detail=response["error"])

    return response


@router.get("/{account_id}/statement", response_model=schemas.Account)
async def extract_display(account_id: int, db: AsyncSession = Depends(get_db)):
    response = await account_service.get_account_by_id(db=db, id=account_id)

    if not response:
        raise HTTPException(status_code=404, detail="Conta não encontrada")

    return response


@router.post("/",
             response_model=schemas.Account,
             status_code=201)
async def create_new_account(account_data: schemas.AccountCreate,
                             db: AsyncSession = Depends(get_db)):

    response = await account_service.create_account(db=db,
                                                    account_data=account_data)

    return response


@router.post("/token", response_model=schemas.Token)
async def login_for_access_token(
    db: AsyncSession = Depends(get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
):
    user = await user_service.get_user_by_username(db,
                                                   username=form_data.username)

    if not user or not security.verify_password(form_data.password,
                                                user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = security.create_access_token(
        data={"sub": user.username}
    )

    return {"access_token": access_token, "token_type": "bearer"}
