import logging
from fastapi import HTTPException
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user import UserRepository
from app.models.user import User
from app.schemas.user_request import UserCreate, UserResponse

logger = logging.getLogger(__name__)

pwd_context = CryptContext(schemes=["bcrypt"], default="bcrypt")

class UserService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.user_repo = UserRepository(db)

    async def create_user(self, user_create: UserCreate) -> UserResponse:
        existing_user = await self.user_repo.get_by_username(user_create.username)
        if existing_user:
            raise HTTPException(status_code=422, detail="Username already exists")

        user = User(
            username=user_create.username,
            password=pwd_context.hash(user_create.password),
            role="USER"  # DEFAULT ROLE
        )
        saved_user = await self.user_repo.save(user)
        return UserResponse.model_validate(saved_user)

    async def get_all_users(self) -> list[UserResponse]:
        users = await self.user_repo.get_all()
        return [UserResponse.model_validate(user) for user in users]

    async def delete_user(self, id: int) -> None:
        user = await self.user_repo.get_by_id(id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        await self.user_repo.delete(user)