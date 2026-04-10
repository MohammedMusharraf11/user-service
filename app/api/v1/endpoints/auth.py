from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
# FIXME: unresolved — from app.db.session import get_db
from app.services.auth import AuthService
from app.schemas.login_request import LoginRequestCreate
from app.schemas.auth_response import AuthResponseCreate

router = APIRouter()

@router.post("/login", response_model=AuthResponseCreate)
async def login(
    request: LoginRequestCreate,
    db: AsyncSession = Depends(get_db)
):
    service = AuthService(
        db=db,
        authentication_manager=None,  # This should be injected properly
        jwt_service=None,  # This should be injected properly
        user_details_service=None  # This should be injected properly
    )
    return await service.login(request)