from fastapi import HTTPException
from app.repositories.user import UserRepository
from app.models.user import User
import logging

logger = logging.getLogger(__name__)

class CustomUserDetailsService:
    def __init__(self, db) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    async def load_user_by_username(self, username: str):
        user = await self.user_repo.get_by_username(username)
        if user is None:
            logger.info(f"User not found with username: {username}")
            raise HTTPException(status_code=404, detail="User not found")
        return user