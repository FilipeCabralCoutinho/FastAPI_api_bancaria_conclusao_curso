from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Account(Base):
    __tablename__ = "accounts"
    client = Column(String)
    account_id = Column(Integer, primary_key=True, index=True,
                        autoincrement=True)
    balance = Column(Float)
    transactions = relationship("Transaction",
                                back_populates="account",
                                lazy="selectin")


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    time = Column(DateTime, default=datetime.now)
    account_id = Column(Integer, ForeignKey("accounts.account_id"))
    type = Column(String, nullable=False)
    value = Column(Float, nullable=False)
    account = relationship("Account",
                           back_populates="transactions",
                           lazy="selectin")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
