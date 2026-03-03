from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.repositories.clients import get_client_by_email
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.client import ClientCreate, ClientUpdate, ClientResponse
from app.repositories.clients import (
    create_client,
    get_all_clients,
    get_client_by_id,
    update_client,
    delete_client,
)

router = APIRouter(prefix="/clients", tags=["clients"])


@router.post("", response_model=ClientResponse)
def create(
    payload: ClientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_client(db, payload.name, payload.email, payload.phone)


@router.get("", response_model=list[ClientResponse])
def list_all(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_all_clients(db)


@router.get("/{client_id}", response_model=ClientResponse)
def get_one(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return client


@router.put("/{client_id}", response_model=ClientResponse)
def update(
    client_id: int,
    payload: ClientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    return update_client(db, client, payload.dict())


@router.delete("/{client_id}")
def delete(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    delete_client(db, client)
    return {"message": "Cliente removido com sucesso"}

existing = get_client_by_email(db, payload.email)
if existing:
    raise HTTPException(status_code=400, detail="E-mail do cliente já cadastrado.")