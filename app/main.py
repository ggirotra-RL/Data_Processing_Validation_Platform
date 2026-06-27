"""FastAPI application factory and root service metadata endpoint."""

from fastapi import FastAPI

from app.api.routes import router as api_router


def create_app() -> FastAPI:
    """Build the FastAPI application and register shared API routes.

    The app exposes a small root endpoint for service metadata and mounts the
    versioned API router under ``/api`` so the ETL endpoints stay grouped
    together.
    """
    app = FastAPI(
        title="Automated Data Processing & Validation Platform",
        version="0.1.0",
        description="Backend service for ETL execution, validation, and storage.",
    )

    @app.get("/", tags=["meta"])
    async def root() -> dict[str, str]:
        """Return a minimal health-style payload for the service root."""
        return {
            "service": "data-platform",
            "status": "ok",
            "docs": "/docs",
        }

    app.include_router(api_router, prefix="/api")
    return app


app = create_app()
