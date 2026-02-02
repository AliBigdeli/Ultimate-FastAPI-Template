from datetime import datetime, timedelta
from jose import jwt, JWTError
from core.config import settings


def generate_password_reset_token(user_id: str) -> str:
    payload = {
        "sub": user_id,
        "type": "password_reset",
        "exp": datetime.utcnow() + timedelta(minutes=settings.RESET_TOKEN_EXPIRE_MINUTES),
        "iat": datetime.utcnow(),
    }
    return jwt.encode(payload, settings.RESET_TOKEN_SECRET_KEY, algorithm=settings.RESET_TOKEN_ALGORITHM)


def decode_password_reset_token(token: str) -> str:
    try:
        payload = jwt.decode(
            token,
            settings.RESET_TOKEN_SECRET_KEY,
            algorithms=[settings.RESET_TOKEN_ALGORITHM],
        )

        if payload.get("type") != "password_reset":
            raise ValueError("Invalid token type")

        return payload.get("sub")

    except JWTError:
        return None
