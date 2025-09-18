from datetime import datetime

from pydantic import BaseModel


class TransactionCreate(BaseModel):
    type: str
    value: float


class AccountCreate(BaseModel):
    client_name: str


class Transaction(BaseModel):
    id: int
    time: datetime
    type: str
    value: float

    # Configuração para o modo ORM
    class Config:
        orm_mode = True


class Account(BaseModel):
    account_id: int
    client: str
    balance: float
    transactions: list[Transaction] = []

    # Configuração para o modo ORM
    class Config:
        orm_mode = True


class User(BaseModel):
    username: str


class UserCreate(User):
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None
