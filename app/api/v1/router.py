"""API v1 router — auto-generated from discovered controllers."""

from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.user import router as user_router
from app.api.v1.endpoints.global_exception_handler import router as global_exception_handler_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(user_router, prefix="/user", tags=["user"])
api_router.include_router(global_exception_handler_router, prefix="/global-exception-handler", tags=["global_exception_handler"])
