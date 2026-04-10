from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
# FIXME: unresolved — from app.db.session import get_db
# FIXME: unresolved — from app.core.security import get_current_user
# FIXME: unresolved — from app.schemas.error_response import ErrorResponse
from app.services.user import UserService
from pydantic import ValidationError
from typing import Dict

router = APIRouter()

@router.exception_handler(InvalidCredentialsException)
async def handle_invalid_credentials(
    request: Request, 
    exc: InvalidCredentialsException, 
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    error = ErrorResponse(
        status_code=401,
        message=str(exc),
        path=request.url.path
    )
    return JSONResponse(content=error.dict(), status_code=401)

@router.exception_handler(UserNotFoundException)
async def handle_user_not_found(
    request: Request, 
    exc: UserNotFoundException, 
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    error = ErrorResponse(
        status_code=404,
        message=str(exc),
        path=request.url.path
    )
    return JSONResponse(content=error.dict(), status_code=404)

@router.exception_handler(ValidationError)
async def handle_validation_errors(
    request: Request, 
    exc: ValidationError
):
    errors: Dict[str, str] = {}
    for error in exc.errors():
        errors[error['loc'][0]] = error['msg']
    return JSONResponse(content=errors, status_code=400)