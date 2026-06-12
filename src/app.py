from fastapi import FastAPI
from src.core.logging import setup_logging, logger
from src.core.config import settings
from src.routers.health import router as health_router
from src.middleware.request_logging import RequestLoggingMiddleware

setup_logging()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        debug=settings.DEBUG,
    )

    # Logging
    logger.info("Initializing FastAPI app")

    # Middleware
    app.add_middleware(RequestLoggingMiddleware)

    # include routers
    app.include_router(health_router)

    return app


app = create_app()
