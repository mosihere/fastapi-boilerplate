import logging
import sys

from src.core.config import settings
from src.core.request_context import request_id_context


class RequestIDFilter(logging.Filter):

    def filter(self, record):
        record.request_id = request_id_context.get()
        return True


def setup_logging():
    log_level = getattr(
        logging,
        settings.LOG_LEVEL.upper(),
        logging.INFO,
    )

    formatter = logging.Formatter(
        (
            "%(asctime)s | "
            "%(levelname)s | "
            "%(request_id)s | "
            "%(name)s | "
            "%(message)s"
        )
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)
    handler.addFilter(RequestIDFilter())

    root_logger = logging.getLogger()

    root_logger.setLevel(log_level)
    root_logger.handlers.clear()
    root_logger.addHandler(handler)


logger = logging.getLogger("app")
