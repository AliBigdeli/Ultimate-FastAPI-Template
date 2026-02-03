from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import settings


# =========================
# Database Engine
# =========================

# Database connection URL loaded from application settings
SQLALCHEMY_DATABASE_URL = settings.SQLALCHEMY_DATABASE_URL

# Create the SQLAlchemy engine
# The engine manages connections to the database
engine = create_engine(SQLALCHEMY_DATABASE_URL)


# =========================
# Session Configuration
# =========================

# Create a configured "Session" class
# - autocommit=False: transactions must be committed manually
# - autoflush=False: changes are flushed to DB only when explicitly committed
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# =========================
# Base Model
# =========================

# Base class for all SQLAlchemy models
# All ORM models should inherit from this Base
Base = declarative_base()


# =========================
# Database Dependency
# =========================

def get_db():
    """
    FastAPI dependency that provides a database session.

    - Creates a new database session for each request
    - Ensures the session is closed after the request finishes
    - Used with `Depends(get_db)` in route handlers
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        # Always close the session to release the connection
        db.close()
