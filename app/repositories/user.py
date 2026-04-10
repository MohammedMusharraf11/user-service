"""Auto-generated repository for User."""

from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User


class UserRepository:
    """Repository for User CRUD operations."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, id: int) -> User | None:
        return self.db.get(User, id)

    def get_all(self) -> list[User]:
        return list(self.db.execute(select(User)).scalars().all())

    def save(self, entity: User) -> User:
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def delete(self, entity: User) -> None:
        self.db.delete(entity)
        self.db.commit()
