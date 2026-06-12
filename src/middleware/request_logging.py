import time
import uuid
import logging

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from src.core.request_context import request_id_context

logger = logging.getLogger("app")


class RequestLoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):
        # 1. Generate request ID
        request_id = str(uuid.uuid4())

        # 2. Start timer
        start_time = time.time()

        # 3. Add request_id to request state
        request_id_context.set(request_id)

        # 4. Process request
        response: Response = await call_next(request)

        # 5. Calculate duration
        duration = (time.time() - start_time) * 1000

        # 6. Add headers to response
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Response-Time-ms"] = str(round(duration, 2))

        # 7. Log request
        logger.info(
            f"{request.method} {request.url.path} "
            f"status={response.status_code} "
            f"time={round(duration, 2)}ms "
        )

        return response
