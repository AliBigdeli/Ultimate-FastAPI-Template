from datetime import datetime, timedelta, timezone
import jwt
from jwt import PyJWTError

from core.config import settings


def generate_password_reset_token(user_id: str) -> str:
    payload = {
        "sub": user_id,
        "type": "password_reset",
        "iat": datetime.now(tz=timezone.utc),
        "exp": datetime.now(tz=timezone.utc)
        + timedelta(minutes=settings.RESET_TOKEN_EXPIRE_MINUTES),
    }

    return jwt.encode(
        payload,
        settings.RESET_TOKEN_SECRET_KEY,
        algorithm=settings.RESET_TOKEN_ALGORITHM,
    )


def decode_password_reset_token(token: str) -> str | None:
    try:
        payload = jwt.decode(
            token,
            settings.RESET_TOKEN_SECRET_KEY,
            algorithms=[settings.RESET_TOKEN_ALGORITHM],
        )

        if payload.get("type") != "password_reset":
            return None

        return payload.get("sub")

    except PyJWTError:
        return None
