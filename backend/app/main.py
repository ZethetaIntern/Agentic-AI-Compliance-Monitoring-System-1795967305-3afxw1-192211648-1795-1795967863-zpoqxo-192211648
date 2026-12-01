import hmac
import logging
import threading
import time
from collections import defaultdict, deque
from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db import Base, SessionLocal, engine
from app.models import Case, Evidence
from app.services.audit import append_event

configure_logging()
logger = logging.getLogger("compliance.api")


def seed_demo_data() -> None:
    if not get_settings().demo_mode:
        return
    db = SessionLocal()
    try:
        if db.query(Case).filter(Case.demo.is_(True)).first():
            return
        case = Case(
            title="DEMO · Transaction pattern review",
            description="Synthetic example: repeated transactions require analyst review.",
            demo=True,
        )
        db.add(case)
        db.flush()
        db.add(
            Evidence(
                case_id=case.id,
                kind="TRANSACTION",
                source="DEMO DATA · generated fixture",
                summary="Synthetic unusual deposit pattern across multiple branches; no actual customer or account data.",
                provenance={"fixture": True, "source_id": "DEMO-TX-001"},
                demo=True,
            )
        )
        db.add(
            Evidence(
                case_id=case.id,
                kind="COMMUNICATION",
                source="DEMO DATA · generated fixture",
                summary="Synthetic communication mentions a confidential transaction and asks to avoid normal review.",
                provenance={
                    "fixture": True,
                    "source_id": "DEMO-COMM-001",
                },
                demo=True,
            )
        )
        append_event(db, case, "demo.case_seeded", {"label": "DEMO DATA", "fixture": True})
        db.commit()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(_: FastAPI):
    if get_settings().app_env != "production":
        Base.metadata.create_all(engine)
    seed_demo_data()
    yield


settings = get_settings()
app = FastAPI(
    title="Agentic AI Compliance Monitoring System",
    version="0.1.0",
    description="Evidence-backed compliance monitoring prototype. Alerts are review signals, not legal findings.",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)
if settings.app_env == "production":
    tokens = [settings.api_viewer_token, settings.api_reviewer_token, settings.api_admin_token]
    if any(len(token) < 32 for token in tokens) or len(set(tokens)) != len(tokens):
        raise RuntimeError("Production requires three distinct API role tokens of at least 32 characters")
    origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()]
    if not origins or any(not origin.startswith("https://") or "*" in origin for origin in origins):
        raise RuntimeError("Production CORS_ORIGINS must contain exact HTTPS origins")
    if not settings.database_url.startswith(("postgres://", "postgresql://", "postgresql+psycopg://")):
        raise RuntimeError("Production requires PostgreSQL; SQLite is not supported")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)
app.include_router(router, prefix=settings.api_prefix)

_requests_by_client: dict[str, deque] = defaultdict(deque)
_rate_lock = threading.Lock()


@app.middleware("http")
async def access_and_rate_limits(request: Request, call_next):
    now = datetime.now(UTC)
    client = request.client.host if request.client else "unknown"
    window = timedelta(minutes=1)
    limit = (
        10
        if request.url.path.startswith(f"{settings.api_prefix}/imports/")
        else settings.api_rate_limit_per_minute
    )
    if settings.app_env == "production":
        with _rate_lock:
            calls = _requests_by_client[client]
            while calls and now - calls[0] >= window:
                calls.popleft()
            if len(calls) >= limit:
                return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})
            calls.append(now)

    if settings.app_env == "production" and request.url.path.startswith(settings.api_prefix):
        if request.url.path == f"{settings.api_prefix}/health" and request.method == "GET":
            return await call_next(request)
        if request.method == "OPTIONS":
            return await call_next(request)
        bearer = request.headers.get("Authorization", "")
        presented = bearer.removeprefix("Bearer ") if bearer.startswith("Bearer ") else ""
        roles = {
            "viewer": settings.api_viewer_token,
            "reviewer": settings.api_reviewer_token,
            "admin": settings.api_admin_token,
        }
        role = next(
            (
                name
                for name, token in roles.items()
                if token and hmac.compare_digest(presented, token)
            ),
            None,
        )
        if role is None:
            return JSONResponse(status_code=401, content={"detail": "Bearer token required"}, headers={"WWW-Authenticate": "Bearer"})
        minimum = "viewer"
        if request.method not in {"GET", "HEAD", "OPTIONS"}:
            minimum = "reviewer"
        if (
            request.url.path.endswith("/provider-check")
            or request.url.path.endswith("/sources/check")
            or (request.url.path.startswith(f"{settings.api_prefix}/sources/") and request.method != "GET")
            or ("/settings/" in request.url.path and request.method != "GET")
        ):
            minimum = "admin"
        if list(roles).index(role) < list(roles).index(minimum):
            return JSONResponse(status_code=403, content={"detail": "Insufficient role"})
    return await call_next(request)


@app.middleware("http")
async def request_context(request, call_next):
    correlation_id = request.headers.get("X-Correlation-ID", str(uuid4()))[:128]
    started = time.monotonic()
    response = await call_next(request)
    response.headers["X-Correlation-ID"] = correlation_id
    logger.info(
        "request.completed method=%s path=%s status=%s duration_ms=%s correlation_id=%s",
        request.method,
        request.url.path,
        response.status_code,
        int((time.monotonic() - started) * 1000),
        correlation_id,
    )
    return response


@app.exception_handler(Exception)
async def unhandled_error(_: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "The request could not be completed.", "error_type": type(exc).__name__},
    )
