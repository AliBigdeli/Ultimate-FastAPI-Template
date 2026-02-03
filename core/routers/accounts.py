from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from fastapi.responses import JSONResponse
from helpers.reset_password import generate_password_reset_token, decode_password_reset_token
from schemas.accounts import (LoginRequestSchema,
                              ChangePasswordRequestSchema,
                              ResetPasswordRequestSchema,
                              SetNewPasswordSchema,
                              RegisterRequestSchema
                              )
from models.accounts import UserModel
from sqlalchemy.orm import Session
from core.database import get_db
from auth.jwt_cookie_auth import (
    generate_access_token,
    generate_refresh_token,
    decode_refresh_token
)

from core.config import settings
from core.email_util import send_templated_email
from messages.auth import Messages
from auth.jwt_cookie_auth import get_authenticated_user
import secrets
import uuid
from i18n.translator import _


router = APIRouter(
    prefix="/accounts/api/v1",
    tags=["accounts"]
)


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    request: RegisterRequestSchema,
    db: Session = Depends(get_db)
):
    existing_user = db.query(UserModel).filter_by(email=request.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.user_already_exists
        )

    user = UserModel(
        email=request.email,
        username=request.username,
    )
    user.set_password(request.password)

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "detail": Messages.registered_successfully,
        "user_id": user.id,
        "email": user.email
    }


@router.post("/login")
async def login(request: LoginRequestSchema, db: Session = Depends(get_db)):
    user_obj = db.query(UserModel).filter_by(email=request.email).first()
    if not user_obj or not user_obj.verify_password(request.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=_(Messages.invalid_credentials),
        )

    access_token = generate_access_token(str(user_obj.id))
    refresh_token = generate_refresh_token(str(user_obj.id))
    csrf_token = secrets.token_urlsafe(32)

    response = JSONResponse({
        "user_id": user_obj.id,
        "email": user_obj.email,
        "type": user_obj.type,
        "detail":  Messages.logged_in_successfully
    }, status_code=status.HTTP_200_OK)

    # Set the tokens in the cookies
    response.set_cookie("access_token", access_token,
                        httponly=settings.AUTH_COOKIE_HTTPONLY,
                        secure=settings.AUTH_COOKIE_SECURE,
                        samesite=settings.AUTH_COOKIE_SAMESITE)
    response.set_cookie("refresh_token", refresh_token,
                        httponly=settings.AUTH_COOKIE_HTTPONLY,
                        secure=settings.AUTH_COOKIE_SECURE,
                        samesite=settings.AUTH_COOKIE_SAMESITE)
    response.set_cookie("csrf_token", csrf_token,
                        httponly=False, secure=settings.AUTH_COOKIE_SECURE,
                        samesite=settings.AUTH_COOKIE_SAMESITE)
    response.set_cookie(
        key="sid",
        value=str(uuid.uuid4()),
        httponly=settings.AUTH_COOKIE_HTTPONLY,
        secure=settings.AUTH_COOKIE_SECURE,
        samesite=settings.AUTH_COOKIE_SAMESITE
    )
    return response


@router.post("/refresh-token")
async def refresh_token(request: Request, db: Session = Depends(get_db)):
    if refresh_token := request.cookies.get("refresh_token"):
        user_id = decode_refresh_token(refresh_token)
        user = db.query(UserModel).filter_by(id=user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=Messages.user_not_found)
        new_access_token = generate_access_token(user_id)
        csrf_token = secrets.token_urlsafe(32)
        response = JSONResponse(
            content={"detail": Messages.token_refreshed_successfully}, status_code=status.HTTP_200_OK)
        response.set_cookie("access_token", new_access_token,
                            httponly=settings.AUTH_COOKIE_HTTPONLY, secure=settings.AUTH_COOKIE_SECURE, samesite=settings.AUTH_COOKIE_SAMESITE)
        response.set_cookie("csrf_token", csrf_token,
                            httponly=False, secure=settings.AUTH_COOKIE_SECURE, samesite=settings.AUTH_COOKIE_SAMESITE)

        if not request.cookies.get("sid"):
            response.set_cookie(
                key="sid",
                value=str(uuid.uuid4()),
                httponly=settings.AUTH_COOKIE_HTTPONLY,
                secure=settings.AUTH_COOKIE_SECURE,
                samesite=settings.AUTH_COOKIE_SAMESITE
            )
        return response

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=Messages.refresh_token_not_found,
    )


@router.post("/logout")
def logout():
    response = JSONResponse(
        content={"detail": Messages.logged_out_successfully})
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    response.delete_cookie("csrf_token")
    return response


@router.post("/change-password")
async def change_password(
    request: ChangePasswordRequestSchema,
    current_user: UserModel = Depends(get_authenticated_user),
    db: Session = Depends(get_db)
):
    if request.new_password != request.new_password1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.new_passwords_not_match
        )

    user = db.query(UserModel).filter(UserModel.id == current_user.id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.user_not_found
        )

    if not user.verify_password(request.old_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.old_password_incorrect
        )

    user.set_password(request.new_password)
    db.commit()

    return {"detail": Messages.password_updated_successfully}


@router.get("/me")
async def session_verify(
    current_user: UserModel = Depends(get_authenticated_user),
):

    return JSONResponse({
        "is_authenticated": True,
        "user": {
            "id": current_user.id,
            "email": current_user.email,
            "username": current_user.username,
            "type": current_user.type,
        }
    })


@router.post("/password/reset")
async def reset_password(
    request: ResetPasswordRequestSchema,
    db: Session = Depends(get_db)
):
    user = db.query(UserModel).filter_by(email=request.email).first()

    # Prevent user enumeration
    if not user:
        return {"detail": Messages.password_reset_email_sent}

    reset_token = generate_password_reset_token(str(user.id))

    reset_url = (
        f"{settings.FRONTEND_URL}/reset-password"
        f"?token={reset_token}"
    )

    await send_templated_email(
        subject="Reset your password",
        recipients=[user.email],
        template_name="emails/password_reset.html",
        context={
            "username": user.username or user.email,
            "reset_url": reset_url,
            "app_name": settings.MAIL_FROM_NAME,
        }
    )

    return {"detail": Messages.password_reset_email_sent}


@router.post("/password/set-new")
async def set_new_password(
    request: SetNewPasswordSchema,
    db: Session = Depends(get_db)
):
    if request.new_password != request.new_password1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.new_passwords_not_match
        )

    user_id = decode_password_reset_token(request.token)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.token_invalid_expired
        )

    user = db.query(UserModel).filter_by(id=user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=Messages.user_not_found
        )

    user.set_password(request.new_password)
    db.commit()

    return {"detail": Messages.password_updated_successfully}
