# i18n/translator.py
import gettext
from pathlib import Path
from fastapi import Request
from contextvars import ContextVar

class TranslationManager:
    """
    Manages translations per-request using ContextVar.
    Reads Accept-Language header or query param for language.
    """
    _request_ctx_var: ContextVar[Request] = ContextVar("request")
    _instance = None  # singleton instance

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Absolute path to locales folder
        self.locales_dir = Path(__file__).parent / "locales"

    @classmethod
    def set_request(cls, request: Request):
        """Store current request in ContextVar"""
        cls._request_ctx_var.set(request)

    @classmethod
    def get_request(cls) -> Request | None:
        """Get current request, if available"""
        try:
            return cls._request_ctx_var.get()
        except LookupError:
            return None

    @classmethod
    def get_language(cls) -> str:
        """
        Get language from query param 'lang' or Accept-Language header.
        Default is 'en'.
        """
        req = cls.get_request()
        if req:
            # Priority: query param ?lang=fa
            lang = req.query_params.get("lang")
            if not lang:
                lang = req.headers.get("Accept-Language", "en")
                if ',' in lang:
                    lang = lang.split(',')[0]
            return lang.lower()
        return "en"

    def translate(self, text: str) -> str:
        """
        Translate the given text using .mo files
        """
        lang = self.get_language()        
        try:
            translation = gettext.translation(
                domain="messages",       # must match your messages.mo
                localedir=str(self.locales_dir),
                languages=[lang],
                fallback=False           # raises error if not found
            )
        except FileNotFoundError:
            # fallback to English if .mo not found
            translation = gettext.translation(
                domain="messages",
                localedir=str(self.locales_dir),
                languages=["en"],
                fallback=True
            )
        return translation.gettext(text)


# single global instance
_manager = TranslationManager()


def _(text: str) -> str:
    """
    Shortcut function for translation.
    Use inside request handlers only.
    """
    return _manager.translate(text)


# ================================
# USAGE IN FASTAPI
# ================================

# app.py
# from fastapi import FastAPI
# from i18n.translator import LanguageMiddleware, _

# app = FastAPI()
# app.add_middleware(LanguageMiddleware)

# @app.get("/hello")
# def hello():
#     return {"message": _("Your account has been created successfully.")}
