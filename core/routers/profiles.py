from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.profiles import ProfileModel
from models.accounts import UserModel
from schemas.profiles import ProfileResponseSchema, ProfileUpdateRequestSchema, ProfileUpdateResponseSchema
from auth.jwt_cookie_auth import get_authenticated_user
from messages.profiles import Messages

router = APIRouter(
    prefix="/profiles/api/v1",
    tags=["profiles"]
)


@router.get("/profile", response_model=ProfileResponseSchema, status_code=status.HTTP_200_OK)
def get_profile(
    db: Session = Depends(get_db),
    user: UserModel = Depends(get_authenticated_user)
):
    profile = db.query(ProfileModel).filter(
        ProfileModel.user_id == user.id).first()

    if not profile:
        profile = ProfileModel(user_id=user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)

    return {
        "email": user.email,
        "first_name": profile.first_name,
        "last_name": profile.last_name,
        "fullname": profile.full_name,
    }


@router.put("/profile", response_model=ProfileUpdateResponseSchema, status_code=status.HTTP_200_OK)
def update_profile(
    request: ProfileUpdateRequestSchema,
    db: Session = Depends(get_db),
    user: UserModel = Depends(get_authenticated_user)
):

    profile = db.query(ProfileModel).filter(
        ProfileModel.user_id == user.id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=Messages.profile_not_found)

    update_data = request.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)

    return {
        "first_name": profile.first_name,
        "last_name": profile.last_name,
        "detail": Messages.profile_updated_success
    }
