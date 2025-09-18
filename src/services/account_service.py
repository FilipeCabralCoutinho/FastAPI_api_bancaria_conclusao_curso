from src.models import models
from src.schemas import schemas

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select


async def get_account_by_id(db: AsyncSession, id: int):
    """
    Busca uma conta pelo ID.
    """
    query = select(models.Account).where(models.Account.account_id == id)
    result = await db.execute(query)

    return result.scalars().first()


async def transaction_execute(db: AsyncSession,
                              transaction_data: schemas.TransactionCreate,
                              account_id: int):
    """
    Executa uma transação (depósito ou saque).
    """
    account_selectioned = await get_account_by_id(db, id=account_id)

    if not account_selectioned:
        return {"error": "Conta não encontrada"}

    new_transaction = models.Transaction(
        type=transaction_data.type,
        value=transaction_data.value,
        account_id=account_id
    )

    if transaction_data.type == "Depositar":
        account_selectioned.balance += transaction_data.value
        db.add(new_transaction)

    elif transaction_data.type == "Sacar":
        if transaction_data.value < 0:
            return {"error": "Valor de saque deve ser positivo"}

        if account_selectioned.balance < transaction_data.value:
            return {"error": "Saldo insuficiente"}

        account_selectioned.balance -= transaction_data.value
        db.add(new_transaction)

    else:
        return {"error": "Tipo de transação inválido"}

    await db.commit()
    await db.refresh(account_selectioned)
    await db.refresh(new_transaction)

    return account_selectioned


async def create_account(db: AsyncSession,
                         account_data: schemas.AccountCreate):
    """
    Cria uma nova conta.
    """
    new_account = models.Account(client=account_data.client_name, balance=0)
    db.add(new_account)
    await db.commit()
    await db.refresh(new_account)

    return new_account
