from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import ValidationError, BaseModel, EmailStr
import jwt

from app.config import settings


class CurrentUser(BaseModel):
    id: str


def decode_access_token(token: str) -> CurrentUser:
    try:
        payload = jwt.decode(
            jwt=token,
            key=settings.jwt_secret.get_secret_value(),
            algorithms=[settings.jwt_algorithm],
        )

        if payload.get("type") != "access":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

        return CurrentUser(id=payload["sub"])

    except (jwt.PyJWTError, ValidationError, KeyError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(HTTPBearer()),
) -> CurrentUser:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    return decode_access_token(credentials.credentials)
