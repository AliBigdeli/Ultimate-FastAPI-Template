from fastapi import Query, Request, APIRouter, Depends
from utils.paginations import paginate, PaginatedResponse
from schemas.users import UserListSchema
from auth.jwt_cookie_auth import get_authenticated_user
from core.database import get_db
from sqlalchemy.orm import Session
from models.accounts import UserModel
from fastapi import HTTPException, status

router = APIRouter(
    prefix="/users/api/v1",
    tags=["users"]
)


@router.get(
    "/users",
    response_model=PaginatedResponse[UserListSchema]
)
async def list_users(
    request: Request,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):

    query = db.query(UserModel).order_by(UserModel.created_date.desc())

    return paginate(
        query=query,
        schema=UserListSchema,
        request=request,
        page=page,
        page_size=page_size
    )
