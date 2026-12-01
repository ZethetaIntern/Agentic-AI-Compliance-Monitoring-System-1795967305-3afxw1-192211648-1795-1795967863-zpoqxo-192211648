import logging
import time
from contextlib import asynccontextmanager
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
                    "authorized": True,
                    "authorization_ref": "DEMO-ARCHIVE-AUTH-001",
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
    Base.metadata.create_all(engine)
    seed_demo_data()
    yield


app = FastAPI(
    title="Agentic AI Compliance Monitoring System",
    version="0.1.0",
    description="Evidence-backed compliance monitoring prototype. Alerts are review signals, not legal findings.",
    lifespan=lifespan,
)
settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)
app.include_router(router, prefix=settings.api_prefix)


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
