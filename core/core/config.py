from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # =========================
    # Database Configuration
    # =========================

    # SQLAlchemy database connection URL
    # Example:
    # postgresql://postgres:postgres@postgresdb:5432/postgres
    SQLALCHEMY_DATABASE_URL: str


    # =========================
    # Authentication / JWT
    # =========================

    # Secret key used to sign JWT access & refresh tokens
    # ⚠️ MUST be changed in production
    AUTH_JWT_SECRET_KEY: str = "change me"

    # JWT signing algorithm
    AUTH_JWT_ALGORITHM: str = "HS256"

    # Access token expiration time (in minutes)
    AUTH_ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    # Refresh token expiration time (in days)
    AUTH_REFRESH_TOKEN_EXPIRE_DAYS: int = 7


    # =========================
    # Authentication Cookies
    # =========================

    # If True, cookies cannot be accessed via JavaScript
    AUTH_COOKIE_HTTPONLY: bool = False

    # If True, cookies are only sent over HTTPS
    # Should be False for local HTTP development
    AUTH_COOKIE_SECURE: bool = True

    # SameSite policy for auth cookies
    # Possible values: "lax", "strict", "none"
    AUTH_COOKIE_SAMESITE: str = "none"


    # =========================
    # Password Reset Tokens
    # =========================

    # Secret key used for password reset tokens
    # Defaults to AUTH_JWT_SECRET_KEY
    RESET_TOKEN_SECRET_KEY: str = AUTH_JWT_SECRET_KEY

    # Algorithm used for password reset tokens
    RESET_TOKEN_ALGORITHM: str = AUTH_JWT_ALGORITHM

    # Password reset token expiration time (in minutes)
    RESET_TOKEN_EXPIRE_MINUTES: int = 30


    # =========================
    # Email (SMTP) Configuration
    # =========================

    # SMTP username (if authentication is required)
    MAIL_USERNAME: str = ""

    # SMTP password (if authentication is required)
    MAIL_PASSWORD: str = ""

    # Default "from" email address
    MAIL_FROM: str = "no-reply@example.com"

    # SMTP server port
    MAIL_PORT: int = 25

    # SMTP server hostname
    # Default points to smtp4dev container
    MAIL_SERVER: str = "smtp4dev"

    # Display name for outgoing emails
    MAIL_FROM_NAME: str = "Admin"

    # Enable STARTTLS encryption
    MAIL_STARTTLS: bool = False

    # Enable SSL/TLS encryption
    MAIL_SSL_TLS: bool = False

    # Whether SMTP credentials should be used
    USE_CREDENTIALS: bool = False


    # =========================
    # Sentry (Error Monitoring)
    # =========================

    # Enable or disable Sentry error tracking
    SENTRY_ENABLE: bool = False

    # Sentry DSN (Data Source Name)
    SENTRY_DSN: str = "https://1456b6321c7a228236474c08f45a718f@sentry.hamravesh.com/9594"

    # Environment name for Sentry
    # Possible values: dev / stage / prod
    SENTRY_ENVIRONMENT: str = "dev"


    # =========================
    # Frontend Configuration
    # =========================

    # Frontend base URL (used for redirects, emails, CORS, etc.)
    FRONTEND_URL: str = "http://localhost:5173"


# Instantiate settings (values are loaded from env variables automatically)
settings = Settings()
