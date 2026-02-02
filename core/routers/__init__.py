# routers/__init__.py
from .accounts import router as accounts_router
from .profiles import router as profile_router
from .users import router as users_router



routers_list = [
    accounts_router,
    profile_router,
    users_router
]
