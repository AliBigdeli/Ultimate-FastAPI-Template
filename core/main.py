from fastapi import FastAPI, HTTPException

from fastapi_cache import FastAPICache
from fastapi_cache.backends.inmemory import InMemoryBackend
from fastapi.exceptions import RequestValidationError

from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.gzip import GZipMiddleware
from utils.exceptions import (
    custom_validation_exception_handler,
    validation_exception_handler,
    http_exception_handler,
    unhandled_exception_handler,
)
from core.config import settings
from routers import routers_list
from i18n.middleware import LanguageMiddleware

# sentry configs
import sentry_sdk
if settings.SENTRY_ENABLE:
    sentry_sdk.init(
        dsn=settings.SENTRY_DSN,
        # Add data like request headers and IP for users,
        # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
        traces_sample_rate=1.0,  # change in production
        environment=settings.SENTRY_ENVIRONMENT,
        send_default_pii=True,
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize FastAPI Cache
    FastAPICache.init(InMemoryBackend())
    print("Cache initialized with InMemoryBackend")

    # Yield control to the application
    yield

    # Shutdown: Perform cleanup if needed
    print("Application shutting down")


app = FastAPI(lifespan=lifespan, docs_url="/swagger")

# register gzip middleware for compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# register cors middleware for access management
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000",
                   "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Add language middleware to handle language preference
app.add_middleware(LanguageMiddleware)

# Register exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


# Include public routers
for r in routers_list:
    app.include_router(r)



@app.get("/sentry-test")
def sentry_test():
    division_by_zero = 1 / 0

