from sqlalchemy.orm import Session
from app.models.client import Client


def create_client(db: Session, name: str, email: str, phone: str | None):
    client = Client(name=name, email=email, phone=phone)
    db.add(client)
    db.commit()
    db.refresh(client)
    return client


def get_all_clients(db: Session):
    return db.query(Client).all()


def get_client_by_id(db: Session, client_id: int):
    return db.query(Client).filter(Client.id == client_id).first()


def get_client_by_email(db: Session, email: str):
    return db.query(Client).filter(Client.email == email).first()


def update_client(db: Session, client: Client, data: dict):
    for key, value in data.items():
        if value is not None:
            setattr(client, key, value)

    db.commit()
    db.refresh(client)
    return client


def delete_client(db: Session, client: Client):
    db.delete(client)
    db.commit()