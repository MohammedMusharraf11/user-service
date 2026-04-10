import logging
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user import UserRepository
from app.models.user import User
from app.schemas.login_request import LoginRequestCreate
from app.schemas.auth_response import AuthResponseCreate
# FIXME: unresolved — from app.security.jwt_service import JwtService
# FIXME: unresolved — from app.security.user_details_service import UserDetailsService
# FIXME: unresolved — from app.security.authentication_manager import AuthenticationManager

logger = logging.getLogger(__name__)

class AuthService:
    def __init__(self, 
                 db: AsyncSession, 
                 authentication_manager: AuthenticationManager,
                 jwt_service: JwtService,
                 user_details_service: UserDetailsService) -> None:
        self.db = db
        self.authentication_manager = authentication_manager
        self.jwt_service = jwt_service
        self.user_details_service = user_details_service
        self.user_repo = UserRepository(db)

    async def login(self, request: LoginRequestCreate) -> AuthResponseCreate:
        try:
            await self.authentication_manager.authenticate(request.username, request.password)
            user_details = await self.user_details_service.load_user_by_username(request.username)
            token = self.jwt_service.generate_token(user_details)
            return AuthResponseCreate(token=token)
        except Exception as e:
            logger.error(f"Error during login: {e}")
            raise HTTPException(status_code=401, detail="Invalid credentials")