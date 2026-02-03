# ================================
# Middleware for FastAPI
# ================================
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from .translator import TranslationManager
class LanguageMiddleware(BaseHTTPMiddleware):
    """
    Middleware that sets the request in TranslationManager context.
    Must be added to FastAPI app.
    """
    async def dispatch(self, request: Request, call_next):
        TranslationManager.set_request(request)
        response = await call_next(request)
        return response