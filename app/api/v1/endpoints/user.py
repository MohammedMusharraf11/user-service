from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
# FIXME: unresolved — from app.db.session import get_db
from app.services.user import UserService
from app.schemas.user_request import UserCreate, UserResponse
# FIXME: unresolved — from app.core.security import get_current_user

router = APIRouter()

@router.get("")
async def get_all_users(db: AsyncSession = Depends(get_db)) -> list[UserResponse]:
    service = UserService(db)
    return await service.get_all_users()

@router.post("", status_code=201)
async def create_user(body: UserCreate, db: AsyncSession = Depends(get_db)) -> UserResponse:
    service = UserService(db)
    return await service.create_user(body)

@router.delete("/{id}", status_code=204)
async def delete_user(id: int, db: AsyncSession = Depends(get_db), current_user: str = Depends(get_current_user)) -> None:
    service = UserService(db)
    await service.delete_user(id)