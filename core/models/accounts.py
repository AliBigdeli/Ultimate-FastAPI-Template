from sqlalchemy import Column, String, Integer, func, DateTime, Enum, Boolean
from sqlalchemy.orm import relationship
from core.database import Base
from passlib.context import CryptContext
import enum


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserType(str, enum.Enum):
    admin = "admin"
    user = "user"


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    type = Column(Enum(UserType), nullable=False, default=UserType.user)
    is_staff = Column(Boolean, default=False)
    is_active = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    created_date = Column(DateTime(timezone=True), default=func.now())
    updated_date = Column(DateTime(timezone=True),
                          default=func.now(), onupdate=func.now())

    profile = relationship(
        "ProfileModel", back_populates="user", uselist=False, cascade="all, delete")

    def hash_password(self, plain_password: str) -> str:
        """Hashes the given password using bcrypt."""
        return pwd_context.hash(plain_password)

    def verify_password(self, plain_password: str) -> bool:
        """Verifies the given password against the stored hash."""
        return pwd_context.verify(plain_password, self.password)

    def set_password(self, plain_text: str) -> None:
        self.password = self.hash_password(plain_text)
