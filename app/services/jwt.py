import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException
from app.models.user import User
import logging
logger = logging.getLogger(__name__)

SECRET_KEY = "my-super-secure-secret-key-my-super-secure-secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

class JwtService:
    def __init__(self) -> None:
        pass

    def generate_token(self, user: User) -> str:
        try:
            payload = {
                "sub": user.username,
                "exp": datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
            }
            return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
        except Exception as e:
            logger.error(f"Error generating token: {e}")
            raise HTTPException(status_code=500, detail="Internal Server Error")

    def is_token_valid(self, token: str, user: User) -> bool:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return payload["sub"] == user.username and datetime.utcnow() < datetime.utcfromtimestamp(payload["exp"])
        except jwt.ExpiredSignatureError:
            return False
        except jwt.InvalidTokenError:
            return False
        except Exception as e:
            logger.error(f"Error validating token: {e}")
            raise HTTPException(status_code=500, detail="Internal Server Error")

    def extract_username(self, token: str) -> str:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return payload["sub"]
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")
        except Exception as e:
            logger.error(f"Error extracting username: {e}")
            raise HTTPException(status_code=500, detail="Internal Server Error")

    def is_token_expired(self, token: str) -> bool:
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return datetime.utcnow() >= datetime.utcfromtimestamp(payload["exp"])
        except jwt.ExpiredSignatureError:
            return True
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")
        except Exception as e:
            logger.error(f"Error checking token expiration: {e}")
            raise HTTPException(status_code=500, detail="Internal Server Error")

    def extract_all_claims(self, token: str) -> dict:
        try:
            return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")
        except Exception as e:
            logger.error(f"Error extracting claims: {e}")
            raise HTTPException(status_code=500, detail="Internal Server Error")