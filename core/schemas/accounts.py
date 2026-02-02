from pydantic import BaseModel, EmailStr, field_validator, ValidationInfo, Field, model_validator
import re
from typing import Optional
from messages.auth import Messages
from utils.exceptions import CustomValidationException


class UserInfoSchema(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    fullname: str
    avatar: Optional[str] = None


class LoginResponseSchema(BaseModel):
    access_token: str
    refresh_token: str
    user_id: int
    email: EmailStr
    user_info: UserInfoSchema
    detail: str


class LoginRequestSchema(BaseModel):
    email: EmailStr = "user@example.com"
    password: str = "A@a1234567"

    @field_validator('email', mode='before')
    def validate_email(cls, v):
        if not v:
            raise CustomValidationException(Messages.email_missing)
        return v

    @field_validator('password', mode='before')
    def validate_password(cls, v):
        if not v:
            raise CustomValidationException(Messages.password_missing)
        return v


class RegisterRequestSchema(BaseModel):
    username: str = "user"
    email: EmailStr = "user@example.com"
    password: str = "A@a1234567"
    password1: str = "A@a1234567"

    @field_validator("password")
    def validate_password(cls, value):
        if not re.search(r"[A-Z]", value):
            raise CustomValidationException(
                Messages.password_must_contain_uppercase)
        if not re.search(r"[a-z]", value):
            raise CustomValidationException(
                Messages.password_must_contain_lowercase)
        if not re.search(r"[0-9]", value):
            raise CustomValidationException(
                Messages.password_must_contain_digit)
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            raise CustomValidationException(
                Messages.password_must_contain_special_char)
        print("pass validate test")
        return value

    @field_validator("password1")
    def passwords_match(cls, value, values: ValidationInfo):
        data = values.data
        if "password" in data and value != data["password"]:
            raise CustomValidationException(Messages.passwords_not_match)
        print("pass match test")
        return value


class RegisterResponseSchema(BaseModel):
    detail: str


class ChangePasswordRequestSchema(BaseModel):
    old_password: str
    new_password: str
    new_password1: str


class ResetPasswordRequestSchema(BaseModel):
    email: EmailStr


class SetNewPasswordSchema(BaseModel):
    token: str = Field(..., max_length=600)
    new_password: str = Field(..., min_length=6, max_length=68)
    new_password1: str = Field(..., min_length=6, max_length=68)

    @model_validator(mode="after")
    def passwords_match(cls, values):
        if values.new_password != values.new_password1:
            raise CustomValidationException(Messages.passwords_not_match)
        return values
