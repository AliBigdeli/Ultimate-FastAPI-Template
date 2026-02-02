from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SQLALCHEMY_DATABASE_URL: str

    AUTH_JWT_SECRET_KEY: str = "change me"
    AUTH_ACCESS_TOKEN_EXPIRE_MINUTES: int = 15  # minutes
    AUTH_REFRESH_TOKEN_EXPIRE_DAYS: int = 7  # days
    AUTH_COOKIE_HTTPONLY: bool = False
    AUTH_COOKIE_SECURE: bool = True
    AUTH_COOKIE_SAMESITE: str = "none"
    AUTH_JWT_ALGORITHM: str = "HS256"

    RESET_TOKEN_SECRET_KEY: str = AUTH_JWT_SECRET_KEY
    RESET_TOKEN_ALGORITHM: str = AUTH_JWT_ALGORITHM
    RESET_TOKEN_EXPIRE_MINUTES: int = 30

    MAIL_USERNAME: str = ""
    MAIL_PASSWORD: str = ""
    MAIL_FROM: str = "no-reply@example.com"
    MAIL_PORT: int = 25
    MAIL_SERVER: str = "smtp4dev"
    MAIL_FROM_NAME: str = "Admin"
    MAIL_STARTTLS: bool = False
    MAIL_SSL_TLS: bool = False
    USE_CREDENTIALS: bool = False

    SENTRY_ENABLE: bool = False
    SENTRY_DSN: str = "https://1456b6321c7a228236474c08f45a718f@sentry.hamravesh.com/9594"
    SENTRY_ENVIRONMENT: str = "dev"  # dev / stage / prod

    FRONTEND_URL: str = "http://localhost:5173"


settings = Settings()
